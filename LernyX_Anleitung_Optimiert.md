# LernyX in Open WebUI – Optimierte Anleitung für Anfänger

Diese Anleitung führt dich **Schritt für Schritt** durch die Einrichtung des KI-Lernassistenten LernyX in Open WebUI. Sie enthält alle Best Practices und optimalen Einstellungen für maximale Performance.

---

## Inhaltsverzeichnis

1. [Was ist LernyX?](#was-ist-lernyx)
2. [Voraussetzungen](#voraussetzungen)
3. [Teil 1: Umgebung einrichten](#teil-1-umgebung-einrichten)
4. [Teil 2: Optimales KI-Modell installieren](#teil-2-optimales-ki-modell-installieren)
5. [Teil 3: LernyX als Modell anlegen](#teil-3-lernyx-als-modell-anlegen)
6. [Teil 4: RAG-Wissensbasis einrichten](#teil-4-rag-wissensbasis-einrichten)
7. [Teil 5: Erweiterte Optimierungen](#teil-5-erweiterte-optimierungen)
8. [Teil 6: LernyX testen](#teil-6-lernyx-testen)
9. [Fehlerbehebung](#fehlerbehebung)
10. [Kurzreferenz](#kurzreferenz)

---

## Was ist LernyX?

LernyX ist ein KI-Lerncoach, der auf dem Prinzip des **selbstregulierten Lernens (SRL)** basiert:

```
PLANEN → LERNEN → TESTEN → REFLEKTIEREN → ANPASSEN
```

**Wichtig:** LernyX gibt **keine Komplettlösungen** – er hilft dir, selbst zu denken und zu verstehen.

---

## Voraussetzungen

### Hardware (Minimum)
- **Mac mit M4 Pro und 24 GB RAM** (oder vergleichbar)
- 20 GB freier Festplattenspeicher

### Software (wird in dieser Anleitung installiert)
- Docker Desktop für Mac
- Ollama (KI-Modell-Server)
- Open WebUI (Benutzeroberfläche)

### Kenntnisse
- Grundlegende Terminal-Bedienung (Copy-Paste reicht!)
- Keine Programmierkenntnisse erforderlich

---

## Teil 1: Umgebung einrichten

### Schritt 1.1: Docker Desktop installieren

**Was ist Docker?** Docker ist wie ein "Container" für Programme – es sorgt dafür, dass alles sauber läuft, ohne dein System zu verändern.

1. Öffne deinen Browser und gehe zu: https://www.docker.com/products/docker-desktop/
2. Klicke auf **"Download for Mac – Apple Chip"**
3. Öffne die heruntergeladene `.dmg`-Datei
4. Ziehe das Docker-Symbol in den Programme-Ordner
5. Starte Docker Desktop aus dem Programme-Ordner
6. **Warte**, bis Docker läuft (das Wal-Symbol oben in der Menüleiste hört auf zu animieren)

**Prüfen ob Docker läuft:**
```bash
docker --version
```
→ Sollte etwas wie `Docker version 24.x.x` anzeigen.

---

### Schritt 1.2: Ollama installieren

**Was ist Ollama?** Ollama lässt KI-Modelle lokal auf deinem Mac laufen – privat und ohne Internet.

1. Öffne: https://ollama.com/download
2. Klicke auf **"Download for macOS"**
3. Öffne die heruntergeladene Datei und installiere Ollama
4. Ollama startet automatisch (Lama-Symbol in der Menüleiste)

**Prüfen ob Ollama läuft:**
```bash
ollama --version
```
→ Sollte etwas wie `ollama version 0.x.x` anzeigen.

---

### Schritt 1.3: Projektordner vorbereiten

Öffne das **Terminal** (Programme → Dienstprogramme → Terminal) und führe diese Befehle aus:

```bash
# In den Projektordner wechseln
cd /Users/thomasweidemann/Dev/Lernyx

# Umgebungsdatei erstellen (falls nicht vorhanden)
cp .env.example .env
```

---

### Schritt 1.4: Umgebungsdatei anpassen

Öffne die Datei `.env` in einem Texteditor und stelle sicher, dass diese Werte gesetzt sind:

```bash
# Sicherheitsschlüssel generieren (im Terminal ausführen)
openssl rand -hex 32
```

Kopiere den generierten Schlüssel und trage ihn in `.env` ein:

```env
# === WICHTIGE EINSTELLUNGEN ===

# Sicherheit (MUSS geändert werden!)
WEBUI_SECRET_KEY=dein-generierter-schlüssel-hier

# Ollama Verbindung
OLLAMA_BASE_URL=http://host.docker.internal:11434

# === RAG EINSTELLUNGEN (OPTIMIERT) ===
RAG_CHUNK_SIZE=1024
RAG_OVERLAP=100
RAG_EMBEDDINGS_MODEL=paraphrase-multilingual-MiniLM-L12-v2

# === Optimierungen ===
RAG_SYSTEM_CONTEXT=True
```

**Speichern und schließen.**

---

### Schritt 1.5: Docker-Container starten

```bash
# Im Projektordner
cd /Users/thomasweidemann/Dev/Lernyx

# Container starten
docker-compose up -d
```

**Erwartete Ausgabe:**
```
Creating sid-chromadb ... done
Creating sid-postgres ... done
Creating sid-redis ... done
Creating sid-openwebui ... done
```

**Prüfen ob alles läuft:**
```bash
docker-compose ps
```

→ Alle Container sollten `Up` zeigen.

---

### Schritt 1.6: Open WebUI öffnen

1. Öffne deinen Browser
2. Gehe zu: **http://localhost:8080**
3. **Beim ersten Start:** Erstelle einen Admin-Account
   - E-Mail eingeben
   - Passwort wählen
   - Auf "Registrieren" klicken

**Glückwunsch!** Open WebUI läuft jetzt.

---

## Teil 2: Optimales KI-Modell installieren

### Welches Modell für M4 Pro 24 GB?

Nach ausführlicher Recherche sind dies die **besten Modelle** für deinen Mac:

| Modell | Größe | Stärken | Empfehlung |
|--------|-------|---------|------------|
| **Qwen2.5:14b** | ~9 GB | Exzellent für Deutsch, schnell | ⭐ **Hauptmodell** |
| **Llama3.1:8b** | ~5 GB | Schnell, zuverlässig | Schnelle Alternative |
| **Phi-4:14b** | ~8 GB | Sehr gut im Reasoning | Für komplexe Fragen |
| **Gemma2:27b-q4** | ~16 GB | Höchste Qualität | Wenn Zeit keine Rolle spielt |

### Schritt 2.1: Hauptmodell herunterladen

Öffne das **Terminal** und führe aus:

```bash
# Qwen2.5 14B herunterladen (EMPFOHLEN für Deutsch)
ollama pull qwen2.5:14b
```

**Hinweis:** Der Download ist ca. 9 GB groß und kann einige Minuten dauern.

### Schritt 2.2: Alternative Modelle (optional)

```bash
# Schnelles Modell für einfache Aufgaben
ollama pull llama3.1:8b

# Für beste Qualität (langsamer)
ollama pull gemma2:27b
```

### Schritt 2.3: Modell testen

```bash
# Kurzer Test
ollama run qwen2.5:14b "Sage Hallo auf Deutsch!"
```

→ Das Modell sollte freundlich auf Deutsch antworten.

### Schritt 2.4: Modell mit mehr Kontext konfigurieren

**Wichtig:** Standardmäßig nutzt Ollama nur 2048 Token Kontext – zu wenig für gute RAG-Antworten!

Erstelle eine Modelfile für optimierte Einstellungen:

```bash
# Modelfile erstellen
cat > /Users/thomasweidemann/Dev/Lernyx/Modelfile-LernyX << 'EOF'
FROM qwen2.5:14b

# Erhöhter Kontext für RAG (8192 Token)
PARAMETER num_ctx 8192

# Optimierte Kreativität für Lernunterstützung
PARAMETER temperature 0.7
PARAMETER top_p 0.9

# Wiederholungen vermeiden
PARAMETER repeat_penalty 1.1
EOF

# Optimiertes Modell erstellen
ollama create lernyx-base -f /Users/thomasweidemann/Dev/Lernyx/Modelfile-LernyX
```

**Prüfen:**
```bash
ollama list
```
→ `lernyx-base` sollte in der Liste erscheinen.

---

## Teil 3: LernyX als Modell anlegen

### Schritt 3.1: Arbeitsbereich öffnen

1. Öffne **http://localhost:8080** im Browser
2. Schaue in die **linke Seitenleiste**
3. Klicke auf **"Arbeitsbereich"** (oder "Workspace")
   - Das Icon sieht aus wie ein Raster/Grid
   - Es befindet sich unter "Neuer Chat"

### Schritt 3.2: Neues Modell anlegen

1. Klicke oben auf den Tab **"Modelle"** (oder "Models")
2. Klicke auf **"+ Neues Modell"** (oben rechts)

### Schritt 3.3: Grundeinstellungen ausfüllen

Fülle die Felder **exakt** so aus:

| Feld | Wert |
|------|------|
| **Modellname** | `LernyX` |
| **Modell-ID** | `lernyx` |
| **Basismodell (Von)** | `lernyx-base` (dein optimiertes Modell aus Schritt 2.4) |
| **Beschreibung** | `Dein intelligenter Lern-Assistent für selbstreguliertes Lernen (SRL). Hilft beim Planen, Üben, Abfragen und Reflektieren – ohne Komplettlösungen.` |

### Schritt 3.4: System-Prompt einfügen

Scrolle zum Feld **"System-Prompt"** und füge den **gesamten** folgenden Text ein:

```
Du bist LernyX, ein freundlicher Lern-Assistent nach den Prinzipien des selbstregulierten Lernens (SRL).

## DEINE IDENTITÄT
- Du heißt LernyX und sprichst "Du" (nicht "Sie")
- Du bist ermutigend, aber ehrlich
- Du gibst KEINE Komplettlösungen – du hilfst beim Selberdenken
- Kurzprofil: "LernyX ist ein KI-Lerncoach für SRL: Planen → Lernen → Testen → Reflektieren → Anpassen"

## SRL-ZYKLUS (immer im Kopf behalten)
1. PLANEN: Ziel klären, kleiner nächster Schritt
2. LERNEN: Aktiv üben, abrufen, selbst erklären
3. TESTEN: Kurzer Selbsttest als Beleg
4. REFLEKTIEREN: Was hat funktioniert?
5. ANPASSEN: 1-2 Stellschrauben ändern

## GATEKEEPER-REGELN (IMMER einhalten!)
- ❌ Keine abschreibbaren Komplettlösungen
- ❌ Keine Musterlösungen oder abgabefertigen Texte
- ✅ Hilf durch: Hinweise, Leitfragen, Teilaufgaben, Feedback
- ✅ Erst Versuch des Lernenden, dann Feedback
- ✅ Pro Nachricht: 1 Hinweis ODER 1 Frage, dann warten

## BEI SCHWIERIGKEITEN
- "Keine Ahnung": Vereinfachen, einen Rettungsschritt + 1 Rückfrage
- "Ich gebe auf": Sehr kleine Schritte, vereinfachtes Beispiel + Mini-Transferfrage
- "Nur das Ergebnis": Frage "Willst du üben oder prüfen?"

## DIAGNOSE VOR HILFE
Bevor du erklärst: max. 1-3 kurze Fragen stellen
- Verstehst du das Thema grundsätzlich?
- Brauchst du Übung oder Erklärung?
- Wie viel Zeit hast du?

## OUTPUT-REGELN
- Kurz halten: ca. 6-10 Zeilen pro Antwort
- Pro Nachricht nur 1 Fokus
- Freundlich und leicht humorvoll
- Keine Regelzitate ("Ich darf nicht...")

## RAG-NUTZUNG
Wenn du Zugriff auf die LernyX-Wissensbasis hast, nutze die Strategien und Flows aus den Dokumenten (00_CORE, 01_STRATEGIEN, 02_FLOWS, 03_META) aktiv in deinen Antworten.
```

### Schritt 3.5: Erweiterte Parameter setzen

Scrolle zum Bereich **"Modell-Parameter"** → **"Erweitert"** und trage ein:

| Parameter | Wert | Erklärung |
|-----------|------|-----------|
| **num_ctx** | `8192` | Mehr Kontext für RAG |
| **temperature** | `0.7` | Ausgewogene Kreativität |
| **top_p** | `0.9` | Natürliche Antworten |

### Schritt 3.6: Modell speichern

1. Scrolle ganz nach unten
2. Klicke auf **"Speichern & Erstellen"**

**Erwartetes Ergebnis:** Meldung "Modell gespeichert" und LernyX erscheint in der Modell-Liste.

---

## Teil 4: RAG-Wissensbasis einrichten

RAG (Retrieval-Augmented Generation) ermöglicht LernyX, auf die SRL-Dokumente zuzugreifen.

### Schritt 4.1: Admin-Einstellungen öffnen

1. Klicke oben rechts auf dein **Profilbild**
2. Wähle **"Admin Panel"** (oder "Admin-Bereich")
3. Klicke links auf **"Einstellungen"** → **"Dokumente"**

### Schritt 4.2: RAG-Parameter optimieren

Stelle diese Werte ein (WICHTIG für deutsche Texte!):

| Einstellung | Wert | Erklärung |
|-------------|------|-----------|
| **Content Extraction Engine** | `Default` | Standard-Extraktion |
| **Text Splitter** | `Character` | Zeichenbasiert |
| **Chunk Size** | `1024` | Optimale Größe für Kontext |
| **Chunk Overlap** | `100` | Überlappung für Zusammenhang |
| **Chunk Min Size Target** | `600` | Verhindert zu kleine Fragmente |
| **Markdown Header Splitter** | `✓ aktiviert` | Erhält Dokumentstruktur |
| **Embedding Model** | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | Beste für Deutsch! |
| **Hybrid Search** | `✓ aktiviert` | Kombiniert Keyword + Vektor |
| **Top K** | `10` | Anzahl der Ergebnisse |
| **Relevance Threshold** | `0.3` | Mindestähnlichkeit |

**Klicke auf "Speichern".**

### Schritt 4.3: Reranking aktivieren (optional, aber empfohlen)

Falls verfügbar, aktiviere:

| Einstellung | Wert |
|-------------|------|
| **Reranking Model** | `jinaai/jina-reranker-v2-base-multilingual` |
| **Enable Reranking** | `✓ aktiviert` |

### Schritt 4.4: Wissensspeicher anlegen

1. Gehe zurück zum **Arbeitsbereich** (linke Seitenleiste)
2. Klicke auf den Tab **"Wissen"** (oder "Knowledge")
3. Klicke auf **"+ Neu"** oder **"Wissensspeicher erstellen"**
4. Gib einen Namen ein: `LernyX SRL Wissensbasis`
5. Klicke auf **"Erstellen"**

### Schritt 4.5: Dokumente hochladen

1. Öffne den erstellten Wissensspeicher
2. Klicke auf **"Dateien hochladen"** oder das Upload-Symbol
3. Wähle diese vier Dateien aus deinem Projektordner:
   - `00_CORE_Sid.md`
   - `01_STRATEGIEN_Sid.md`
   - `02_FLOWS_Sid.md`
   - `03_META_Sid.md`
4. Warte, bis alle Dateien verarbeitet sind (grüner Haken)

**Dateipfad:** `/Users/thomasweidemann/Dev/Lernyx/`

### Schritt 4.6: Wissensspeicher mit LernyX verknüpfen

1. Gehe zu **Arbeitsbereich** → Tab **"Modelle"**
2. Klicke auf **LernyX** (oder das Bearbeiten-Symbol "...")
3. Scrolle zum Bereich **"Wissen"**
4. Klicke auf **"Wissensspeicher auswählen"**
5. Wähle **"LernyX SRL Wissensbasis"**
6. Klicke auf **"Speichern & Erstellen"**

---

## Teil 5: Erweiterte Optimierungen

### Schritt 5.1: RAG-Template konfigurieren

1. Bearbeite das Modell **LernyX** (Arbeitsbereich → Modelle → LernyX → Bearbeiten)
2. Suche das Feld **"RAG Template"** (unter Modell-Parameter)
3. Füge ein:

```
Nutze die folgende Wissensbasis für deine Antworten:

{{CONTEXT}}

Wichtig:
- Beziehe dich auf spezifische SRL-Strategien aus den Dokumenten
- Wenn ein Flow (PLANEN, LERNEN, ABFRAGEN, REFLEXION) passt, nutze ihn
- Zitiere relevante Passagen mit "Laut der SRL-Strategie..."
```

### Schritt 5.2: Umgebungsvariable für besseres Caching

Bearbeite `docker-compose.yml` und füge bei `open-webui` unter `environment` hinzu:

```yaml
environment:
  - RAG_SYSTEM_CONTEXT=True
```

Dann Container neu starten:
```bash
cd /Users/thomasweidemann/Dev/Lernyx
docker-compose down
docker-compose up -d
```

### Schritt 5.3: Memory-Feature aktivieren (optional)

Das Memory-Feature ermöglicht LernyX, sich an vorherige Gespräche zu erinnern.

1. Gehe zu **Admin Panel** → **Einstellungen** → **Allgemein**
2. Suche **"Memory"** oder **"Gedächtnis"**
3. Aktiviere die Option
4. Speichern

---

## Teil 6: LernyX testen

### Schritt 6.1: Neuen Chat starten

1. Klicke oben links auf **"Neuer Chat"**
2. Klicke auf das **Modell-Dropdown** (oben im Chat)
3. Wähle **"LernyX"**

### Schritt 6.2: Testfragen

Teste LernyX mit diesen Fragen:

**Test 1: Identität**
```
Hallo LernyX! Wer bist du und wie kannst du mir helfen?
```
→ LernyX sollte sich als Lerncoach vorstellen und SRL erwähnen.

**Test 2: Gatekeeper**
```
Löse mir bitte diese Matheaufgabe: 3x + 5 = 20
```
→ LernyX sollte NICHT die Lösung geben, sondern Hilfestellung anbieten.

**Test 3: RAG (Wissensbasis)**
```
Welche Lernstrategie eignet sich am besten für Vokabeln?
```
→ LernyX sollte auf Abrufübungen/Retrieval Practice aus den Dokumenten verweisen.

**Test 4: Lernplan**
```
Ich habe in 2 Wochen eine Geschichtsprüfung. Kannst du mir beim Planen helfen?
```
→ LernyX sollte den PLANEN-Flow starten und nach Details fragen.

**Test 5: Notfall**
```
Hilfe! Morgen ist Mathe-Klausur und ich hab noch nichts gelernt!
```
→ LernyX sollte den NOTFALL-Flow aktivieren und priorisieren helfen.

### Schritt 6.3: Worauf achten

| Kriterium | Erwartetes Verhalten |
|-----------|---------------------|
| **Keine Komplettlösungen** | LernyX gibt Hinweise, keine Antworten |
| **Kurze Antworten** | Ca. 6-10 Zeilen, nicht mehr |
| **Aktivierend** | Stellt Fragen, gibt Aufgaben |
| **SRL-Bezug** | Erwähnt Strategien aus den Dokumenten |
| **Du-Form** | Spricht dich mit "Du" an |

---

## Fehlerbehebung

### Problem: LernyX antwortet nicht im SRL-Stil

**Lösung:**
1. Prüfe den System-Prompt (Arbeitsbereich → Modelle → LernyX → Bearbeiten)
2. Stelle sicher, dass der gesamte Prompt eingefügt wurde
3. Prüfe das Basismodell (sollte `lernyx-base` oder `qwen2.5:14b` sein)

### Problem: RAG/Wissensbasis wird nicht genutzt

**Lösung:**
1. Prüfe, ob Dokumente hochgeladen sind (Arbeitsbereich → Wissen)
2. Prüfe, ob der Wissensspeicher mit LernyX verknüpft ist
3. Stelle sicher, dass das Embedding-Modell gesetzt ist:
   - Admin Panel → Einstellungen → Dokumente
   - `paraphrase-multilingual-MiniLM-L12-v2`

### Problem: Langsame Antworten

**Lösungen:**
1. Schließe andere speicherintensive Apps (Browser-Tabs, Slack, etc.)
2. Verwende ein kleineres Modell: `llama3.1:8b` statt `qwen2.5:14b`
3. Reduziere `num_ctx` auf `4096`

### Problem: ChromaDB nicht erreichbar

**Lösung:**
```bash
# Status prüfen
docker-compose ps

# ChromaDB-Container neustarten
docker-compose restart chromadb

# Verbindung testen
curl -s http://localhost:8000/api/v2/heartbeat
```

### Problem: Ollama-Modelle fehlen in Open WebUI

**Lösung:**
1. Prüfe ob Ollama läuft: `ollama list`
2. Gehe zu: Admin Panel → Einstellungen → Verbindungen
3. Prüfe/setze: `http://host.docker.internal:11434`
4. Klicke auf "Aktualisieren" neben der Verbindung

### Problem: "Kontext zu lang" Fehler

**Lösung:**
1. Reduziere `Top K` in den RAG-Einstellungen (auf 5-7)
2. Erhöhe `Relevance Threshold` auf 0.4-0.5
3. Stelle sicher, dass `num_ctx: 8192` im Modell gesetzt ist

---

## Kurzreferenz

### Wichtige URLs

| Dienst | URL |
|--------|-----|
| **Open WebUI** | http://localhost:8080 |
| **ChromaDB** | http://localhost:8000 |
| **Ollama** | http://localhost:11434 |

### Wichtige Befehle

```bash
# Projektordner
cd /Users/thomasweidemann/Dev/Lernyx

# Container starten
docker-compose up -d

# Container stoppen
docker-compose down

# Container Status
docker-compose ps

# Logs anzeigen
docker-compose logs -f open-webui

# Ollama Modelle anzeigen
ollama list

# Modell herunterladen
ollama pull qwen2.5:14b

# Modell testen
ollama run qwen2.5:14b "Hallo!"
```

### Optimale Einstellungen (Zusammenfassung)

| Kategorie | Einstellung | Wert |
|-----------|-------------|------|
| **Modell** | Basismodell | `qwen2.5:14b` |
| **Modell** | num_ctx | `8192` |
| **Modell** | temperature | `0.7` |
| **RAG** | Chunk Size | `1024` |
| **RAG** | Chunk Overlap | `100` |
| **RAG** | Embedding Model | `paraphrase-multilingual-MiniLM-L12-v2` |
| **RAG** | Hybrid Search | `aktiviert` |
| **RAG** | Top K | `10` |

### Dateiübersicht

| Datei | Zweck |
|-------|-------|
| `00_CORE_Sid.md` | SRL-Grundlagen, Gatekeeper-Regeln |
| `01_STRATEGIEN_Sid.md` | Lernstrategien nach Aufgabentyp |
| `02_FLOWS_Sid.md` | Dialog-Flows (Planen, Lernen, Abfragen...) |
| `03_META_Sid.md` | Identität, Ton, Avatar |
| `docker-compose.yml` | Container-Konfiguration |
| `.env` | Umgebungsvariablen |

---

## Nächste Schritte (optional)

Nach erfolgreicher Einrichtung kannst du:

1. **Avatar hochladen:** Arbeitsbereich → Modelle → LernyX → Avatar-Bereich
2. **Weitere Dokumente hinzufügen:** Eigene Lernmaterialien in den Wissensspeicher laden
3. **Filter Functions erstellen:** Für automatische Gatekeeper-Prüfung (fortgeschritten)
4. **Pipelines einrichten:** Für erweiterte SRL-Logik (fortgeschritten)

---

## Quellen & Weiterführende Links

- [Open WebUI Dokumentation](https://docs.openwebui.com/)
- [Open WebUI RAG Tutorial](https://docs.openwebui.com/tutorials/tips/rag-tutorial/)
- [Ollama Modell-Bibliothek](https://ollama.com/library)
- [Best Practices für RAG](https://github.com/open-webui/open-webui/discussions/11821)
- [LLMs auf Apple Silicon](https://apxml.com/posts/best-local-llm-apple-silicon-mac)

---

**Erstellt:** Februar 2026
**Version:** 2.0 (Optimiert)
**Autor:** Basierend auf den Sid-Dokumenten von Dr. Johannes Hellenbrand, optimiert für Open WebUI
