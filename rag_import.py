#!/usr/bin/env python3
"""
Sid Lernboard - RAG Import Skript
Lädt alle Sid-Dokumente in ChromaDB für RAG (Retrieval-Augmented Generation)
"""

import os
import sys
from pathlib import Path
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import hashlib
import json

class SidRAGImporter:
    def __init__(self, chroma_url="http://localhost:8000"):
        """Initialisiere RAG Importer"""
        self.chroma_url = chroma_url
        self.client = chromadb.HttpClient(host="localhost", port=8000)
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Erstelle Sammlungen für verschiedene Dokument-Kategorien
        self.collections = {
            'core': self.client.get_or_create_collection(name="sid_core"),
            'strategies': self.client.get_or_create_collection(name="sid_strategies"),
            'flows': self.client.get_or_create_collection(name="sid_flows"),
            'meta': self.client.get_or_create_collection(name="sid_meta")
        }
    
    def chunk_text(self, text, chunk_size=512, overlap=50):
        """Teile Text in Chunks mit Overlap"""
        chunks = []
        words = text.split()
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk.strip())
        
        return chunks
    
    def generate_document_id(self, text):
        """Generiere eindeutige ID für Dokument"""
        return hashlib.md5(text.encode()).hexdigest()[:12]
    
    def import_markdown_file(self, file_path, category):
        """Importiere ein Markdown-File in RAG-Datenbank"""
        print(f"\n📄 Importiere: {file_path.name} → Kategorie: {category}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Teile in Chunks
        chunks = self.chunk_text(content, chunk_size=512, overlap=50)
        
        # Extrahiere Metadaten aus Markdown
        metadata = {
            'source': str(file_path),
            'filename': file_path.name,
            'category': category,
            'total_chunks': len(chunks)
        }
        
        # Generiere Embeddings
        embeddings = self.embedding_model.encode(chunks, convert_to_numpy=True).tolist()
        
        # Generiere IDs
        doc_id = self.generate_document_id(content)
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        
        # Füge zur Sammlung hinzu
        self.collections[category].add(
            documents=chunks,
            embeddings=embeddings,
            metadatas=[metadata for _ in range(len(chunks))],
            ids=ids
        )
        
        print(f"✅ {len(chunks)} Chunks importiert")
        return len(chunks)
    
    def import_all_documents(self, base_path="."):
        """Importiere alle Sid-Dokumente"""
        print("🚀 Starte RAG Import für Sid Lernboard...")
        
        total_chunks = 0
        
        # Mapping von Dateien zu Kategorien
        file_mapping = {
            '00_CORE_Sid.md': 'core',
            '01_STRATEGIEN_Sid.md': 'strategies',
            '02_FLOWS_Sid.md': 'flows',
            '03_META_Sid.md': 'meta'
        }
        
        # Importiere alle Dateien
        for filename, category in file_mapping.items():
            file_path = Path(base_path) / filename
            if file_path.exists():
                try:
                    chunks = self.import_markdown_file(file_path, category)
                    total_chunks += chunks
                except Exception as e:
                    print(f"❌ Fehler beim Import von {filename}: {e}")
            else:
                print(f"⚠️  Datei nicht gefunden: {filename}")
        
        # Zusammenfassung
        print(f"\n📊 Import-Zusammenfassung:")
        print(f"   Gesamt-Chunks importiert: {total_chunks}")
        print(f"   Kategorien: {len(self.collections)}")
        
        for category, collection in self.collections.items():
            count = collection.count()
            print(f"   - {category}: {count} Chunks")
        
        return total_chunks
    
    def search_documents(self, query, category=None, n_results=3):
        """Suche nach Dokumenten"""
        query_embedding = self.embedding_model.encode([query], convert_to_numpy=True).tolist()
        
        if category and category in self.collections:
            results = self.collections[category].query(
                query_embeddings=query_embedding,
                n_results=n_results
            )
        else:
            # Suche in allen Sammlungen
            all_results = []
            for coll_name, collection in self.collections.items():
                results = collection.query(
                    query_embeddings=query_embedding,
                    n_results=n_results
                )
                all_results.append((coll_name, results))
            return all_results
        
        return results
    
    def test_search(self):
        """Test-Suche mit typischen Fragen"""
        print("\n🔍 Test-Suche...")
        
        test_queries = [
            "Wie kann ich Vokabeln lernen?",
            "Was ist SRL?",
            "Wie erstelle ich einen Lernplan?",
            "Was mache ich bei Panik vor einer Prüfung?",
            "Welche Strategien eignen sich für die Grundschule?"
        ]
        
        for query in test_queries:
            print(f"\n❓ {query}")
            results = self.search_documents(query, n_results=1)
            
            if results and 'documents' in results and results['documents']:
                doc = results['documents'][0][0]
                print(f"📝 Antwort: {doc[:150]}...")
            else:
                print("⚠️  Keine Ergebnisse gefunden")


def main():
    """Hauptfunktion"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Sid RAG Import Skript')
    parser.add_argument('--base-path', default='.', help='Basispfad zu den Dokumenten')
    parser.add_argument('--test', action='store_true', help='Führe Test-Suche durch')
    parser.add_argument('--search', type=str, help='Suche nach einem Begriff')
    
    args = parser.parse_args()
    
    try:
        # Initialisiere Importer
        importer = SidRAGImporter()
        
        # Importiere alle Dokumente
        if not args.search:
            importer.import_all_documents(args.base_path)
        
        # Führe Test-Suche durch
        if args.test:
            importer.test_search()
        
        # Suche nach spezifischem Begriff
        if args.search:
            print(f"\n🔍 Suche: {args.search}")
            results = importer.search_documents(args.search, n_results=3)
            
            if results and 'documents' in results and results['documents']:
                for i, doc in enumerate(results['documents'][0], 1):
                    print(f"\n{i}. {doc[:200]}...")
        
        print("\n✅ RAG Import abgeschlossen!")
        
    except Exception as e:
        print(f"❌ Fehler: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()