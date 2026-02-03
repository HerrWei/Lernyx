#!/usr/bin/env python3
"""
LernyX RAG Import Skript
Importiert die LernyX-Dokumente (Dateien *_Sid.md) in ChromaDB für Retrieval Augmented Generation
"""

import os
import sys
from pathlib import Path

# Wir verwenden nur sentence-transformers für Embeddings, nicht chromadb direkt
# ChromaDB wird über den Docker-Container verwendet
from sentence_transformers import SentenceTransformer
import requests
import json

# Konfiguration
CHROMA_HOST = "localhost"  # Ändern zu "chromadb" wenn aus Docker-Container
CHROMA_PORT = 8000
COLLECTION_NAME = "sid_documents"

# WICHTIG: Diese Werte müssen mit Open WebUI übereinstimmen!
# Siehe Admin Panel → Einstellungen → Dokumente
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"  # Bestes Modell für Deutsch
CHUNK_SIZE = 1024  # Optimiert für komplexe Inhalte
CHUNK_OVERLAP = 100  # 10% Überlappung für Kontext

# Dokumentdateien
DOCUMENT_FILES = [
    "00_CORE_Sid.md",
    "01_STRATEGIEN_Sid.md", 
    "02_FLOWS_Sid.md",
    "03_META_Sid.md"
]

class ChromaDBClient:
    """Einfacher Client für ChromaDB REST API v2"""
    
    def __init__(self, host="localhost", port=8000):
        self.base_url = f"http://{host}:{port}/api/v2"
        
    def create_collection(self, name):
        """Erstellt eine neue Collection"""
        url = f"{self.base_url}/collections"
        headers = {"Content-Type": "application/json"}
        
        # Versuche Collection zu erstellen
        try:
            response = requests.post(url, json={"name": name}, headers=headers, timeout=10)
            if response.status_code == 200:
                print(f"✓ Collection '{name}' erstellt")
                return response.json()
            elif response.status_code == 409:
                print(f"✓ Collection '{name}' existiert bereits")
                # Hole existierende Collection erneut
                collections = requests.get(url, headers=headers).json()
                for coll in collections:
                    if coll["name"] == name:
                        return coll
            else:
                print(f"✗ Fehler beim Erstellen der Collection: {response.status_code}")
                print(f"   Antwort: {response.text}")
                return None
        except requests.exceptions.Timeout:
            print(f"✗ Timeout beim Verbindungsaufbau zu ChromaDB")
            return None
        except Exception as e:
            print(f"✗ Fehler beim Erstellen der Collection: {e}")
            return None
    
    def add_documents(self, collection_id, documents, metadatas=None, embeddings=None):
        """Fügt Dokumente zur Collection hinzu"""
        url = f"{self.base_url}/collections/{collection_id}/add"
        headers = {"Content-Type": "application/json"}
        
        payload = {
            "documents": documents,
            "ids": [f"doc_{i}" for i in range(len(documents))]
        }
        
        if metadatas:
            payload["metadatas"] = metadatas
        if embeddings:
            payload["embeddings"] = embeddings
            
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code in [200, 201]:
            print(f"✓ {len(documents)} Dokument(e) hinzugefügt")
            return True
        else:
            print(f"✗ Fehler beim Hinzufügen: {response.status_code}")
            print(response.text)
            return False

def read_markdown_file(filepath):
    """Liest eine Markdown-Datei und gibt den Inhalt zurück"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except Exception as e:
        print(f"✗ Fehler beim Lesen von {filepath}: {e}")
        return None

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Teilt Text in überlappende Chunks"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        # Wenn möglich, am Satzende oder Absatz umbrechen
        if end < len(text):
            # Suche nach einem Zeilenumbruch in der Nähe
            newline_pos = text.rfind('\n', start, end)
            if newline_pos > start + chunk_size // 2:
                end = newline_pos + 1
        
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start = end - overlap
        
        if start >= len(text):
            break
    
    return chunks

def main():
    print("=" * 60)
    print("LernyX RAG Import Skript")
    print("=" * 60)
    
    # Verbinde mit ChromaDB
    client = ChromaDBClient(CHROMA_HOST, CHROMA_PORT)
    collection = client.create_collection(COLLECTION_NAME)
    
    if not collection:
        print("✗ Konnte Collection nicht erstellen")
        sys.exit(1)
    
    collection_id = collection["id"]
    
    # Prüfe ob ChromaDB läuft
    try:
        response = requests.get(f"{client.base_url}/heartbeat")
        if response.status_code == 200:
            print(f"✓ ChromaDB Server läuft auf {CHROMA_HOST}:{CHROMA_PORT}")
        else:
            print("✗ ChromaDB Server nicht erreichbar")
            sys.exit(1)
    except Exception as e:
        print(f"✗ Fehler beim Verbinden mit ChromaDB: {e}")
        print("Stellen Sie sicher, dass 'docker-compose up' läuft")
        sys.exit(1)
    
    # Lade Embeddings Modell
    print(f"\nLade Embeddings Modell: {MODEL_NAME}")
    try:
        model = SentenceTransformer(MODEL_NAME)
        print(f"✓ Modell geladen")
    except Exception as e:
        print(f"✗ Fehler beim Laden des Modells: {e}")
        sys.exit(1)
    
    # Lese und verarbeite Dokumente
    all_chunks = []
    all_metadatas = []
    
    for filename in DOCUMENT_FILES:
        if not os.path.exists(filename):
            print(f"⚠ Datei nicht gefunden: {filename}")
            continue
        
        print(f"\nVerarbeite: {filename}")
        content = read_markdown_file(filename)
        
        if content:
            chunks = chunk_text(content, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP)
            print(f"  → {len(chunks)} Chunks erstellt")
            
            for i, chunk in enumerate(chunks):
                all_chunks.append(chunk)
                all_metadatas.append({
                    "source": filename,
                    "chunk_id": i,
                    "total_chunks": len(chunks)
                })
    
    if not all_chunks:
        print("✗ Keine Dokumente zum Importieren gefunden")
        sys.exit(1)
    
    print(f"\nGesamt: {len(all_chunks)} Chunks")
    
    # Erzeuge Embeddings
    print("\nErstelle Embeddings...")
    try:
        embeddings = model.encode(all_chunks, show_progress_bar=True)
        print("✓ Embeddings erstellt")
    except Exception as e:
        print(f"✗ Fehler beim Erstellen der Embeddings: {e}")
        sys.exit(1)
    
    # Füge Dokumente zur Collection hinzu
    print("\nImportiere in ChromaDB...")
    success = client.add_documents(
        collection_id,
        all_chunks,
        all_metadatas,
        embeddings.tolist()
    )
    
    if success:
        print("\n" + "=" * 60)
        print("✓ Import erfolgreich abgeschlossen!")
        print(f"  → Collection: {COLLECTION_NAME}")
        print(f"  → Dokumente: {len(all_chunks)} Chunks")
        print("=" * 60)
    else:
        print("\n✗ Import fehlgeschlagen")
        sys.exit(1)

if __name__ == "__main__":
    main()