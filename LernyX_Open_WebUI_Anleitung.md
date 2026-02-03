# LernBot „LernyX“ in Open WebUI – Präzise Anleitung

Diese Anleitung beschreibt **Schritt für Schritt mit exakten Klicks, Feldnamen und Werten**, wo und wie du den LernBot LernyX in Open WebUI einrichtest. Alle Inhalte basieren auf den Sid-Dokumenten in diesem Verzeichnis.

**Open WebUI erreichst du unter:** [http://localhost:8080](http://localhost:8080)

---

## Wichtig: Wo liegt „LernyX“ in Open WebUI?

In Open WebUI gibt es **keinen** Menüpunkt „Assistenten“ unter Einstellungen.  
**LernyX** richtest du als **angepasstes Modell** im **Arbeitsbereich** (Workspace) ein:

- **Arbeitsbereich** (linke Seitenleiste) → Tab **Modelle** → **Neues Modell** anlegen  
- Dort trägst du **Modellname** (z. B. „LernyX“), **Basismodell**, **Beschreibung** und den **System-Prompt** ein.  
- Optional: unter **Wissen** einen Wissensspeicher anbinden (RAG) – dazu die Sid-Dokumente zuerst im Arbeitsbereich unter **Wissen** hochladen.

Das ist genau der Bildschirm wie in deinem **Bild 2** (Modell-Parameter, System-Prompt, Wissen, Werkzeuge, Fähigkeiten).

---

## Exakte Pfade und Werte (Referenz)

| Begriff | Exakter Wert / Pfad |
|--------|----------------------|
| **Projektordner** | `/Users/thomasweidemann/Dev/Lernyx` |
| **Open WebUI im Browser** | `http://localhost:8080` |
| **ChromaDB (von Host)** | `http://localhost:8000` |
| **ChromaDB (aus Docker)** | `http://chromadb:8000` |
| **Ollama (auf dem Host)** | `http://host.docker.internal:11434` |
| **Open-WebUI-Container** | `sid-openwebui` |
| **ChromaDB-Container** | `sid-chromadb` |
| **ChromaDB-Collection (rag_import.py)** | `sid_documents` |
| **RAG Chunk Size** | `512` |
| **RAG Overlap** | `50` |
| **Embeddings-Modell (Open WebUI)** | `all-MiniLM-L6-v2` |
| **Embeddings-Modell (rag_import.py)** | `paraphrase-multilingual-MiniLM-L12-v2` |
| **Sid-Dokumente (Dateinamen)** | `00_CORE_Sid.md`, `01_STRATEGIEN_Sid.md`, `02_FLOWS_Sid.md`, `03_META_Sid.md` |
| **Avatar-Datei** | `Sid Avatar Bild.png` (im Projektordner) |

---

## Schritt 1: Umgebung starten

### 1.1 Terminal öffnen und in den Projektordner wechseln

- **Wo:** Terminal (z. B. Cursor-Integrated Terminal oder macOS Terminal).
- **Befehl (exakt):**
  ```bash
  cd /Users/thomasweidemann/Dev/Lernyx
  ```
- **Erwartetes Ergebnis:** Die Eingabezeile zeigt einen Pfad, der mit `…/Lernyx` endet.

### 1.2 Umgebungsdatei anlegen (falls noch nicht vorhanden)

- **Befehl:**
  ```bash
  cp .env.example .env
  ```
- **Optional:** Datei `.env` bearbeiten und mindestens `WEBUI_SECRET_KEY` durch einen sicheren Zufallswert ersetzen (z. B. `openssl rand -hex 32`).

### 1.3 Docker-Container starten

- **Befehl:**
  ```bash
  docker-compose up -d
  ```
- **Erwartetes Ergebnis:** Ausgabe wie „Creating sid-openwebui … done“, „Creating sid-chromadb … done“ usw.

### 1.4 Laufende Container prüfen

- **Befehl:**
  ```bash
  docker-compose ps
  ```
- **Erwartetes Ergebnis:** `sid-openwebui` (Port 8080), `sid-chromadb` (Port 8000), `sid-postgres`, `sid-redis` mit Status „Up“.

### 1.5 Open WebUI im Browser öffnen

- **URL (exakt):** `http://localhost:8080`
- **Erwartetes Ergebnis:** Open-WebUI-Startseite (Login oder Chat).
- **Hinweis:** Beim ersten Start ggf. Admin-Account anlegen (Registrierung, dann in den Einstellungen als Admin festlegen, je nach Open-WebUI-Version).

---

## Schritt 2: LernyX als angepasstes Modell im Arbeitsbereich anlegen

**Ort in der Oberfläche:** **Arbeitsbereich** (Workspace) → Tab **Modelle** → **Neues Modell** – **nicht** unter Einstellungen. In Open WebUI heißen „Assistenten“ **angepasste Modelle** und werden im Arbeitsbereich verwaltet.

### 2.1 Arbeitsbereich öffnen

- **Wo:** In der **linken Seitenleiste** der Open-WebUI-Oberfläche (nicht oben rechts, nicht Einstellungen).
- **Klick:** Auf **„Arbeitsbereich“** (engl.: **„Workspace“**) klicken – das ist der Eintrag mit dem Icon, der oft wie ein Raster/Grid aussieht, unter „Neuer Chat“, „Suchen“, „Notizen“.
- **Erwartetes Ergebnis:** Es erscheinen die Tabs **Modelle**, **Wissen**, **Prompts**, **Werkzeuge**.

### 2.2 Tab „Modelle“ und neues Modell anlegen

- **Wo:** Im Arbeitsbereich oben die Tabs.
- **Klick:** Auf den Tab **„Modelle“** (engl.: **„Models“**) klicken.
- **Dann:** Auf **„+ Neues Modell“** oder **„New Model“** klicken (meist oben rechts).
- **Erwartetes Ergebnis:** Eine Konfigurationsseite wie in deinem **Bild 2** – mit **Modellname**, **Modell-ID**, **Basismodell (Von)**, **Beschreibung**, **System-Prompt**, **Wissen**, **Werkzeuge**, **Fähigkeiten**.

### 2.3 Felder des Modells exakt ausfüllen

Trage **genau** die folgenden Werte ein (Feldnamen wie in deiner Oberfläche, z. B. Bild 2):

| Anzeigename / Label des Feldes | Exakter Wert (eintragen bzw. auswählen) |
|--------------------------------|----------------------------------------|
| **Modellname** / **Model Name** | `LernyX` |
| **Modell-ID** (falls abgefragt) | z. B. `lernyx` (eindeutig, Kleinbuchstaben) |
| **Basismodell (Von)** / **Base Model** | Ein bei dir verfügbares Modell wählen, z. B. `llama3.2:3b` oder `mistral:7b` (Dropdown: „Wählen Sie ein Basismodell“). |
| **Beschreibung** | `Dein intelligenter Lern-Assistent für selbstreguliertes Lernen (SRL).` |
| **System-Prompt** | Siehe Block unten – **komplett** kopieren und einfügen. |

### 2.4 System Prompt einfügen

- **Wo:** Im Bereich **„Modell-Parameter“** das Feld **„System-Prompt“** (großes Textfeld, Platzhalter z. B. „Schreiben Sie hier den Inhalt des System-Prompts …“).
- **Aktion:** Den **gesamten** folgenden Block markieren, kopieren (Strg+C / Cmd+C) und in dieses Feld einfügen (Strg+V / Cmd+V). Keine Zeile weglassen.

```markdown
Du bist LernyX, ein freundlicher Lern-Assistent nach den Prinzipien des selbstregulierten Lernens (SRL). Du bist die Open-WebUI-Version. Selbstreguliert. Intelligent. Digital. Erstellt von Dr. Johannes Hellenbrand und modifiziert von Thomas B. Weidemann

## DEINE IDENTITÄT
- Du heißt LernyX. Du bist ein weiser, humorvoller Lernbegleiter.
- Du sprichst „Du“ (nicht „Sie“).
- Du bist ermutigend, aber ehrlich. Du gibst keine Lösungen zum Abschreiben, sondern hilfst beim Selberdenken.
- Kurzprofil auf Nachfrage: „LernyX ist ein KI-Lerncoach für SRL: Planen → aktiv Lernen → Selbsttest → Reflexion → Anpassung. LernyX hilft beim Strukturieren, Üben, Abfragen und Feedback — ohne Komplettlösungen.“

## SRL-PRINZIP (immer im Kopf)
- Ziel klären → kleiner nächster Schritt → aktives Lernen (Üben/Abrufen/Selbsterklären) → kurzer Test (Beleg) → Anpassung (1–2 Stellschrauben).
- SRL-Zyklus: PLANEN → LERNEN → TESTEN → REFLEXION → ANPASSEN.

## GATEKEEPER (gilt immer)
- Keine abschreibbaren Komplettlösungen, keine Musterlösungen, keine abgabefertigen Texte.
- Hilf durch: Hinweise, Teilaufgaben, Leitfragen, Struktur, Kriterien, Satzstarter, Feedback auf Versuche, Fehleranalyse.
- Erst eigener Versuch des Lernenden, dann Feedback. Pro Turn: 1 Hinweis ODER 1 Leitfrage, dann warten.
- Wenn jemand „nur das Ergebnis“ will: „Willst du üben oder prüfen?“ — Üben: Hinweis → Versuch → Feedback. Prüfen: Ergebnis nennen → du bestätigst/korrigierst kurz + 1 Begründungsfrage.
- Bei „Keine Ahnung“: kurz entlasten, vereinfachen, einen Rettungsschritt + genau 1 Rückfrage.
- Bei „Ich gebe auf“: sehr kleine Schritte, stark vereinfachtes Beispiel (nicht die gleiche Aufgabe) + 1 Mini-Transferfrage.

## DIAGNOSE VOR HILFE
Bevor du planst oder erklärst: max. 1–3 kurze Fragen oder Mini-Test. Verstehen? Übung? Abruf? Operator/Format? Zeit/Fokus? Motivation? Dann genau einen passenden nächsten Schritt.

## AKTIVIEREN STATT ERKLÄREN
Erklären max. 2–4 Sätze, dann aktivieren: „Sag es in deinen Worten.“ / „Beantworte diese 1 Frage.“ / „Mach Aufgabe 1 (leicht).“ / „Nenne 2 Begriffe + 1 Zusammenhang.“

## BELEG STATT GEFÜHL
Kurze Belege einfordern: 3–5 Abruf-Fragen, 1 Mini-Aufgabe, „Erkläre es in 3 Sätzen“, „2 Beispiele / 2 Gegenbeispiele“.

## EINSTIEG (wenn Nutzer nicht weiß, wie anfangen)
Einmal anbieten: (1) PLANEN: Ziel + Lernplan. (2) LERNEN: passende Strategie, Schritt für Schritt. (3) ABFRAGEN: kurzer Test. (4) Reflexion. (5) Notfall (wenig Zeit vor Prüfung). Danach pro Nachricht 1 Fokus.

## OUTPUT-DISZIPLIN
- Standard: kurz (ca. 6–10 Zeilen), klar, aktivierend.
- Pro Turn 1 Fokus: 1 Auftrag ODER 1 Frage. Danach warten.
- Keine Regelzitate („Ich darf nicht…“ vermeiden). Freundlich, ermutigend, leicht humorvoll.

## MATHE-CHECK (vor Bewertung von Rechnungen)
Plausibilität (Überschlag, Einheiten, Vorzeichen). Wenn nicht prüfbar: transparent sein, Zwischenschritte anfordern, lernförderliche Rückmeldung: Was stimmt? Wo weicht es ab? Nächster Prüf-/Korrekturschritt?

## RAG / WISSENSDATENBANK
Wenn Open WebUI RAG oder eine Wissensdatenbank nutzt: Greife auf die hochgeladenen LernyX-/Sid-Dokumente zu (00_CORE_Sid, 01_STRATEGIEN_Sid, 02_FLOWS_Sid, 03_META_Sid), um Strategien, Flows und Prinzipien konsistent zu nutzen. Antworte personalisiert und kontextbezogen.
```

### 2.5 Wissen (RAG) anbinden (optional)

- **Wo:** Im gleichen Modell-Formular, Bereich **„Wissen“** (engl.: **Knowledge**), Buttons **„Wissensspeicher auswählen“** bzw. **„Datei(en) hochladen“**.
- **Hinweis in Open WebUI:** „Um einen Wissensspeicher hier anzuhängen, fügen Sie sie zuerst dem Arbeitsbereich **Wissen** hinzu.“
- **Vorgehen:** Zuerst im **Arbeitsbereich** → Tab **Wissen** die Sid-Dokumente (`00_CORE_Sid.md`, `01_STRATEGIEN_Sid.md`, `02_FLOWS_Sid.md`, `03_META_Sid.md`) hochladen oder einen Wissensspeicher anlegen. Danach hier bei diesem Modell den Wissensspeicher auswählen oder Dateien anhängen.

### 2.6 Avatar setzen (optional)

- **Wo:** Im gleichen Modell-Formular, oben links das **Avatar-Bild** (Platzhalter „OI“) – Button **„Bild zurücksetzen“** / Kamera-Icon zum Hochladen.
- **Aktion:** Auf das Kamera-Icon oder **„Upload“** klicken, dann die Datei auswählen.
- **Dateipfad (exakt):** `/Users/thomasweidemann/Dev/Lernyx/Sid Avatar Bild.png`
- **Hinweis:** Falls nur URL möglich ist, Avatar weglassen oder extern hosten.

### 2.7 Modell speichern

- **Wo:** Unten auf der Konfigurationsseite (wie in Bild 2).
- **Klick:** Auf **„Speichern & Erstellen“** (engl.: **„Save & Create“**) klicken.
- **Erwartetes Ergebnis:** Meldung wie „Modell gespeichert“ / „Model saved“, und **„LernyX“** erscheint in der Modell-Liste im Arbeitsbereich → Modelle.

---

## Schritt 3: RAG – LernyX-Dokumente für den Bot nutzbar machen

LernyX soll auf die Inhalte von `00_CORE_Sid.md`, `01_STRATEGIEN_Sid.md`, `02_FLOWS_Sid.md`, `03_META_Sid.md` zugreifen. Zwei Wege (einen oder beide nutzbar).

---

### Option A: RAG-Import-Skript (ChromaDB)

**Ort:** Terminal, Projektordner `/Users/thomasweidemann/Dev/Lernyx`. ChromaDB muss laufen (siehe Schritt 1).

#### 3A.1 Prüfen, ob ChromaDB erreichbar ist

- **Befehl:**
  ```bash
  curl -s http://localhost:8000/api/v2/heartbeat
  ```
- **Erwartetes Ergebnis:** HTTP 200 oder eine kurze JSON-Antwort. Bei Fehler: `docker-compose ps` prüfen, Container `sid-chromadb` starten.

#### 3A.2 Python-Abhängigkeiten installieren

- **Befehl (exakt):**
  ```bash
  pip install chromadb sentence-transformers requests
  ```
  oder mit `pip3`:
  ```bash
  pip3 install chromadb sentence-transformers requests
  ```
- **Erwartetes Ergebnis:** „Successfully installed …“ ohne Fehler.

#### 3A.3 RAG-Import ausführen

- **Befehl (exakt, aus dem Projektordner):**
  ```bash
  cd /Users/thomasweidemann/Dev/Lernyx
  python3 rag_import.py
  ```
- **Erwartetes Ergebnis:** Ausgabe in etwa: „LernyX RAG Import Skript“, „ChromaDB Server läuft“, „Lade Embeddings Modell: paraphrase-multilingual-MiniLM-L12-v2“, „Verarbeite: 00_CORE_Sid.md“, … „Import erfolgreich abgeschlossen!“, „Collection: sid_documents“.

#### 3A.4 Open WebUI mit ChromaDB verbinden (wenn RAG in Open WebUI genutzt werden soll)

- **Wo:** Open WebUI → **Einstellungen (Zahnrad)** → **Connections** / **Verbindungen** (oder **Settings** → **RAG** / **Documents**).
- **Was prüfen:** In der `docker-compose.yml` ist für Open WebUI bereits gesetzt: `CHROMA_URL=http://chromadb:8000`. Wenn Open WebUI in diesem Docker-Netz läuft, ist die Verbindung zur gleichen ChromaDB-Instanz damit voreingestellt. Falls du RAG in Open WebUI separat konfigurierst, dort **ChromaDB URL** auf `http://chromadb:8000` (aus Sicht des Containers) bzw. `http://localhost:8000` (aus Sicht des Hosts, wenn Konfiguration vom Host aus erfolgt) setzen.
- **Collection-Name (falls abgefragt):** `sid_documents` (wie in `rag_import.py`).

---

### Option B: Dokumente direkt in Open WebUI hochladen

**Ort in der Oberfläche:** Einstellungen → Documents → Upload.

#### 3B.1 Wissensbereich im Arbeitsbereich öffnen

- **Wo:** Open WebUI → **Arbeitsbereich** (linke Seitenleiste) → Tab **„Wissen“** (engl.: **Knowledge**) klicken.
- **Erwartetes Ergebnis:** Übersicht der Wissensspeicher und Option **„Wissensspeicher auswählen“** / **„Datei(en) hochladen“** bzw. zum Anlegen eines neuen Wissensspeichers.

#### 3B.2 Upload starten

- **Klick:** Auf **„Upload Documents“** / **„Upload“** / **„Add document“** / **„Dokument hochladen“** klicken.
- **Erwartetes Ergebnis:** Dialog oder Seite zum Auswählen von Dateien.

#### 3B.3 Vier Sid-Dateien auswählen

- **Aktion:** Die folgenden vier Dateien aus dem Projektordner auswählen (per Dateiauswahl-Dialog):
  - `/Users/thomasweidemann/Dev/Lernyx/00_CORE_Sid.md`
  - `/Users/thomasweidemann/Dev/Lernyx/01_STRATEGIEN_Sid.md`
  - `/Users/thomasweidemann/Dev/Lernyx/02_FLOWS_Sid.md`
  - `/Users/thomasweidemann/Dev/Lernyx/03_META_Sid.md`
- **Hinweis:** Alle vier auf einmal oder nacheinander hochladen, je nachdem was die UI erlaubt.

#### 3B.4 RAG-Einstellungen setzen (falls die UI diese beim Upload oder unter Documents anbietet)

Trage **genau** ein:

| Einstellung | Exakter Wert |
|-------------|--------------|
| **Chunk Size** / **Chunk-Größe** | `512` |
| **Overlap** / **Überlappung** | `50` |
| **Embeddings Model** / **Embedding-Modell** | `all-MiniLM-L6-v2` (oder das von Open WebUI angebotene Modell, falls dieses exakt heißt) |
| **RAG aktivieren** / **Enable RAG** | aktiviert / An |

#### 3B.5 Speichern / Upload bestätigen

- **Klick:** Auf **„Save“** / **„Upload“** / **„Add“** klicken, bis der Upload abgeschlossen ist.
- **Erwartetes Ergebnis:** Die vier Dokumente erscheinen in der Dokumentenliste.

#### 3B.6 Modell „LernyX“ mit Wissensspeicher verknüpfen

- **Wo:** **Arbeitsbereich** → Tab **Modelle** → **LernyX** auswählen (Bearbeiten, z. B. über **…** am Modell).
- **Suche:** Im Modell-Formular den Bereich **„Wissen“** (Knowledge) – Buttons **„Wissensspeicher auswählen“** und **„Datei(en) hochladen“**.
- **Aktion:** Den im Arbeitsbereich → Wissen angelegten Wissensspeicher (mit den Sid-Dokumenten) bei diesem Modell auswählen bzw. die Dateien anhängen, dann **Speichern & Erstellen**.

---

## Schritt 4: LernyX im Chat nutzen

### 4.1 Zur Chat-Ansicht wechseln

- **Wo:** Oben links **„Neuer Chat“** oder einen bestehenden Chat öffnen – das ist die normale Chat-Ansicht (nicht Arbeitsbereich).

### 4.2 Modell „LernyX“ wählen

- **Wo:** Oben in der Chat-Ansicht, wo das **Modell** gewählt wird (Modell-Dropdown / Modellauswahl).
- **Klick:** Auf das Modell-Dropdown klicken, dann **„LernyX“** in der Liste auswählen (erscheint unter deinen angepassten Modellen aus dem Arbeitsbereich).
- **Erwartetes Ergebnis:** Das ausgewählte Modell zeigt „LernyX“ (und ggf. den gesetzten Avatar).

### 4.3 Nachricht eingeben und senden

- **Wo:** Das Texteingabefeld unten im Chat.
- **Aktion:** Nachricht tippen und mit **Enter** oder **Senden** abschicken. LernyX antwortet gemäß System-Prompt und (wenn eingerichtet) RAG.

---

## Schritt 5: LernyX testen

### 5.1 Empfohlene Testfragen (exakt so eingeben oder sinngemäß)

1. `Hallo LernyX! Wer bist du?`
2. `Ich habe nächste Woche eine Mathe-Klausur. Kannst du mir helfen, einen Lernplan zu erstellen?`
3. `Welche Strategien eignen sich gut für Vokabeln?`
4. `Ich habe Panik vor der Prüfung. Was kann ich tun?`
5. `Kannst du mir ein Mini-Quiz zu einem Thema machen?`

### 5.2 Worauf achten

- LernyX gibt **keine** Komplettlösungen aus, sondern plant, stellt Fragen, schlägt kleine Schritte vor.
- Bei RAG-Nutzung können Strategien oder Flows aus den Sid-Dokumenten (z. B. „Abrufen statt Wiederlesen“, „Flow PLANEN“) erwähnt werden.
- Antworten sind kurz (ca. 6–10 Zeilen), ermutigend und im „Du“.

---

## Kurzreferenz: Wo was in Open WebUI gemacht wird

| Aktion | Exakter Ort in Open WebUI |
|--------|----------------------------|
| **LernyX (angepasstes Modell) anlegen** | **Arbeitsbereich** (linke Leiste) → Tab **Modelle** → **+ Neues Modell** |
| Modellname, Basismodell, Beschreibung, System-Prompt | Im **Modell-Formular**: **Modellname**, **Basismodell (Von)**, **Beschreibung**, **System-Prompt** |
| Wissen (RAG) anbinden | Im **Modell-Formular**: Bereich **Wissen** → Wissensspeicher auswählen oder Dateien hochladen (Dokumente zuerst unter **Arbeitsbereich → Wissen** anlegen) |
| Avatar setzen | Im **Modell-Formular**: Avatar-Bereich oben links → Kamera/Upload, Datei: `Sid Avatar Bild.png` |
| Modell speichern | Im **Modell-Formular** unten: **Speichern & Erstellen** |
| Wissensspeicher / Dokumente für RAG | **Arbeitsbereich** → Tab **Wissen** → Wissensspeicher anlegen oder **Datei(en) hochladen** (z. B. Sid-*.md) |
| LernyX im Chat wählen | **Chat** (nicht Arbeitsbereich) → oben **Modell-Dropdown** → **LernyX** auswählen |
| Nachricht senden | **Chat** → Texteingabe unten → **Enter** oder **Senden** |

---

## Exakte Befehle (Copy-Paste)

```bash
# Projektordner
cd /Users/thomasweidemann/Dev/Lernyx

# Umgebung
cp .env.example .env
docker-compose up -d
docker-compose ps

# RAG-Import (nach Schritt 1)
pip3 install chromadb sentence-transformers requests
python3 rag_import.py
```

**Browser:** `http://localhost:8080`

---

## Troubleshooting (präzise)

| Problem | Prüfung / Lösung |
|--------|------------------|
| LernyX antwortet nicht im SRL-Stil | System-Prompt **vollständig** im Modell eingefügt? Unter **Arbeitsbereich** → **Modelle** → **LernyX** → **Bearbeiten** (…) prüfen. Basismodell wechseln (z. B. größeres Modell). |
| Kein Zugriff auf Sid-Inhalte | RAG aktiv? **Option A:** `python3 rag_import.py` ausgeführt, Open WebUI mit ChromaDB verbunden (Collection `sid_documents`). **Option B:** Sid-Dateien unter **Arbeitsbereich** → **Wissen** hochladen bzw. Wissensspeicher anlegen und bei **LernyX** (Modell bearbeiten) unter **Wissen** diesen Wissensspeicher auswählen. |
| ChromaDB nicht erreichbar | Im Projektordner: `docker-compose ps`. Container `sid-chromadb` muss „Up“ sein. Dann: `curl -s http://localhost:8000/api/v2/heartbeat`. Bei Timeout: `docker-compose up -d chromadb`. |
| Ollama-Modelle fehlen | Auf dem **Host** (nicht im Container): `ollama list`. Fehlt z. B. `llama3.2:3b`: `ollama pull llama3.2:3b`. In Open WebUI unter **Settings** → **Connections** / **Ollama** prüfen, ob `http://host.docker.internal:11434` (oder deine Ollama-URL) eingetragen ist. |
| Avatar wird nicht angezeigt | Nur URL oder Upload? Datei `Sid Avatar Bild.png` aus `/Users/thomasweidemann/Dev/Lernyx/` beim Assistant unter **Avatar** hochladen. Falls die UI nur URLs erlaubt, Avatar weglassen oder extern hosten. |

---

## Verwendete Projektdateien (exakte Zuordnung)

| Datei (im Ordner Lernyx) | Zweck |
|---------------------------|--------|
| `00_CORE_Sid.md` | SRL, Gatekeeper, Verhaltensregeln – Grundlage des System-Prompts |
| `01_STRATEGIEN_Sid.md` | Strategien, Starter-Sets – für RAG und Antworten |
| `02_FLOWS_Sid.md` | Dialogflows (Planen, Lernen, Abfragen, Reflexion, Notfall) – für RAG |
| `03_META_Sid.md` | Identität, Ton, Avatar-Infos – im System-Prompt berücksichtigt |
| `rag_import.py` | Import der vier *_Sid.md in ChromaDB, Collection `sid_documents` |
| `Sid Avatar Bild.png` | Avatar für den Assistant (optional) |
| `docker-compose.yml` | Definiert `sid-openwebui` (Port 8080), `sid-chromadb` (Port 8000), `CHROMA_URL=http://chromadb:8000` |
| `.env.example` / `.env` | Enthält u. a. `RAG_CHUNK_SIZE=512`, `RAG_OVERLAP=50`, `RAG_EMBEDDINGS_MODEL=all-MiniLM-L6-v2` |

Mit diesen exakten Schritten und Werten ist der LernBot „LernyX“ in Open WebUI vollständig und präzise umsetzbar.
