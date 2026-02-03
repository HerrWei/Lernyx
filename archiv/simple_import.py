#!/usr/bin/env python3
"""
Einfaches Skript zum Importieren der LernyX-Dokumente (Dateien *_Sid.md) in ChromaDB
Verwendet die native ChromaDB-Bibliothek statt der REST API
"""

from chromadb import Client
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

# Konfiguration
COLLECTION_NAME = "sid_documents"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"

# Dokumentdateien
DOCUMENT_FILES = [
    "00_CORE_Sid.md",
    "01_STRATEGIEN_Sid.md", 
    "02_FLOWS_Sid.md",
    "03_META_Sid.md"
]

def read_markdown_file(filepath):
    """Liest eine Markdown-Datei und gibt den Inhalt zurück"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except Exception as e:
        print(f"✗ Fehler beim Lesen von {filepath}: {e}")
        return None

def chunk_text(text, chunk_size=1000, overlap=200):
    """Teilt Text in überlappende Chunks"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        # Wenn möglich, am Satzende oder Absatz umbrechen
        if end < len(text):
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
    print("LernyX ChromaDB Import Skript")
    print("=" * 60)
    
    # Verbinde mit ChromaDB (lokal im Docker)
    print("\nVerbinde mit ChromaDB...")
    try:
        client = Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory="./chroma_db"
        ))
        print("✓ Verbindung zu ChromaDB hergestellt")
    except Exception as e:
        print(f"✗ Fehler beim Verbinden mit ChromaDB: {e}")
        return
    
    # Prüfe ob Collection existiert
    try:
        existing_collections = client.list_collections()
        if existing_collections:
            for coll in existing_collections:
                if coll.name == COLLECTION_NAME:
                    print(f"✓ Collection '{COLLECTION_NAME}' existiert bereits")
                    collection = coll
                    break
            else:
                print(f"Erstelle Collection '{COLLECTION_NAME}'...")
                collection = client.create_collection(name=COLLECTION_NAME)
        else:
            print(f"Erstelle Collection '{COLLECTION_NAME}'...")
            collection = client.create_collection(name=COLLECTION_NAME)
    except Exception as e:
        print(f"✗ Fehler beim Zugriff auf Collection: {e}")
        return
    
    # Lade Embeddings Modell
    print(f"\nLade Embeddings Modell: {MODEL_NAME}")
    try:
        model = SentenceTransformer(MODEL_NAME)
        print(f"✓ Modell geladen")
    except Exception as e:
        print(f"✗ Fehler beim Laden des Modells: {e}")
        return
    
    # Lese und verarbeite Dokumente
    all_chunks = []
    all_metadatas = []
    
    for filename in DOCUMENT_FILES:
        if not __import__('os').path.exists(filename):
            print(f"⚠ Datei nicht gefunden: {filename}")
            continue
        
        print(f"\nVerarbeite: {filename}")
        content = read_markdown_file(filename)
        
        if content:
            chunks = chunk_text(content, chunk_size=1000, overlap=200)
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
        return
    
    print(f"\nGesamt: {len(all_chunks)} Chunks")
    
    # Erzeuge Embeddings
    print("\nErstelle Embeddings...")
    try:
        embeddings = model.encode(all_chunks, show_progress_bar=True)
        print("✓ Embeddings erstellt")
    except Exception as e:
        print(f"✗ Fehler beim Erstellen der Embeddings: {e}")
        return
    
    # Füge Dokumente zur Collection hinzu
    print("\nImportiere in ChromaDB...")
    try:
        collection.add(
            documents=all_chunks,
            embeddings=embeddings.tolist(),
            metadatas=all_metadatas,
            ids=[f"doc_{i}" for i in range(len(all_chunks))]
        )
        print("✓ Import erfolgreich abgeschlossen!")
        print(f"  → Collection: {COLLECTION_NAME}")
        print(f"  → Dokumente: {len(all_chunks)} Chunks")
    except Exception as e:
        print(f"✗ Fehler beim Importieren: {e}")
        return

if __name__ == "__main__":
    main()