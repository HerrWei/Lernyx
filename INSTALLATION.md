# LernyX Lernboard - Installationsanleitung für Open WebUI

Diese Anleitung führt Sie durch die Installation und Einrichtung des LernyX Lernboards mit Open WebUI auf macOS.

## 📋 Voraussetzungen

- macOS (Ventura, Sonoma oder neuer)
- Docker Desktop installiert
- GitHub CLI (gh) installiert
- Mindestens 8 GB RAM
- Mindestens 20 GB freier Speicherplatz

## 🚀 Schnellstart (5 Minuten)

```bash
# 1. Repository klonen
git clone https://github.com/HerrWei/Lernyx.git
cd Lernyx

# 2. Umgebungsvariablen konfigurieren
cp .env.example .env

# 3. Docker Container starten
docker-compose up -d

# 4. Auf Open WebUI zugreifen
open http://localhost:8080
```

## 📖 Detaillierte Installation

### Schritt 1: Repository klonen

```bash
git clone https://github.com/HerrWei/Lernyx.git
cd Lernyx
```

### Schritt 2: Umgebungsvariablen konfigurieren

Kopieren Sie die Beispiel-Konfiguration und passen Sie diese an:

```bash
cp .env.example .env
```

**WICHTIG:** Passen Sie in der `.env` Datei mindestens folgende Werte an:

```bash
# Ändern Sie dies zu einem sicheren Passwort!
WEBUI_SECRET_KEY=your-very-secure-random-key-here

# Datenbank-Passwörter
POSTGRES_PASSWORD=SidPassword123
MOODLE_ADMIN_PASSWORD=MoodlePassword123
```

Generieren Sie einen sicheren Secret Key:

```bash
openssl rand -hex 32
```

### Schritt 3: Docker Container starten

Starten Sie alle Dienste:

```bash
docker-compose up -d
```

Dies startet:
- **Open WebUI** (http://localhost:8080)
- **PostgreSQL** (http://localhost:5432)
- **Redis** (http://localhost:6379)
- **Ollama** (http://localhost:11434)
- **ChromaDB** (http://localhost:8000)

Prüfen Sie den Status:

```bash
docker-compose ps
```

### Schritt 4: Ollama Modelle laden

Die Modelle werden automatisch beim ersten Start geladen. Sie können dies manuell auslösen:

```bash
# In den Ollama Container
docker exec -it sid-ollama bash

# Modelle laden
ollama pull llama3.2:3b
ollama pull mistral:7b

# Container verlassen
exit
```

### Schritt 5: Open WebUI konfigurieren

1. Öffnen Sie http://localhost:8080 im Browser
2. Erstellen Sie ein Administrator-Konto
3. Verbinden Sie sich mit Ollama:
   - Gehen Sie zu Settings → Models
   - Wählen Sie "Ollama" aus
   - URL: `http://ollama:11434`
4. Testen Sie das Modell:
   - Senden Sie eine Test-Nachricht: "Hallo LernyX!"

### Schritt 6: RAG-Datenbank einrichten

Installieren Sie die notwendigen Python-Pakete:

```bash
pip install chromadb sentence-transformers
```

Importieren Sie alle LernyX-Dokumente (Dateien *_Sid.md) in die RAG-Datenbank:

```bash
python3 rag_import.py
```

Führen Sie eine Test-Suche durch:

```bash
python3 rag_import.py --test
```

Suche nach einem spezifischen Begriff:

```bash
python3 rag_import.py --search "Vokabeln lernen"
```

### Schritt 7: LernyX Lernboard in Open WebUI aktivieren

1. Gehen Sie in Open WebUI zu Settings → Documents
2. Laden Sie die LernyX-Dokumente hoch:
   - `00_CORE_Sid.md`
   - `01_STRATEGIEN_Sid.md`
   - `02_FLOWS_Sid.md`
   - `03_META_Sid.md`
3. Aktivieren Sie "RAG" für diese Dokumente
4. Setzen Sie das Chunk-Size auf 512 und Overlap auf 50

### Schritt 8: Custom Frontend erstellen (Optional)

Für das vollständige LernyX-Design können Sie ein Custom Frontend erstellen:

```bash
mkdir -p frontend/sid-board
cd frontend/sid-board
```

Erstellen Sie eine `index.html` mit dem LernyX-Design (siehe OPEN_WEBUI_IMPLEMENTIERUNG.md).

## 🧪 Testing

Testen Sie die Installation:

```bash
# 1. Prüfen Sie, ob alle Container laufen
docker-compose ps

# 2. Testen Sie Ollama
curl http://localhost:11434/api/generate -d '{"model":"llama3.2:3b","prompt":"Test"}'

# 3. Testen Sie ChromaDB
curl http://localhost:8000/api/v1/heartbeat

# 4. Testen Sie Open WebUI
open http://localhost:8080
```

## 📱 Zugriff auf die Services

| Service | URL | Beschreibung |
|---------|-----|--------------|
| Open WebUI | http://localhost:8080 | Hauptanwendung |
| Ollama API | http://localhost:11434 | AI-Modell API |
| ChromaDB | http://localhost:8000 | RAG-Datenbank |
| PostgreSQL | localhost:5432 | Datenbank |
| Redis | localhost:6379 | Cache |
| Moodle (optional) | http://localhost:8081 | LMS |

## 🔄 Container verwalten

### Alle Container stoppen:

```bash
docker-compose down
```

### Container neustarten:

```bash
docker-compose restart
```

### Logs anzeigen:

```bash
# Alle Logs
docker-compose logs -f

# Spezifischer Service
docker-compose logs -f openwebui
```

### Container neu erstellen:

```bash
docker-compose down
docker-compose up -d --build
```

## 🗑️ Deinstallation

So entfernen Sie LernyX Lernboard vollständig:

```bash
# Container stoppen
docker-compose down

# Volumes löschen
docker-compose down -v

# Images löschen
docker rmi ghcr.io/open-webui/open-webui:main
docker rmi ollama/ollama:latest
docker rmi chromadb/chroma:latest

# Daten löschen
rm -rf data/
```

## 🛠️ Troubleshooting

### Problem: Open WebUI startet nicht

**Lösung:**
```bash
docker-compose logs openwebui
# Prüfen Sie die Logs auf Fehler
```

### Problem: Ollama Modelle werden nicht geladen

**Lösung:**
```bash
docker exec -it sid-ollama bash
ollama pull llama3.2:3b
```

### Problem: RAG Import schlägt fehl

**Lösung:**
```bash
# Prüfen Sie, ob ChromaDB läuft
curl http://localhost:8000/api/v1/heartbeat

# Installieren Sie fehlende Pakete
pip install chromadb sentence-transformers
```

### Problem: Port wird bereits verwendet

**Lösung:**
```bash
# Prüfen Sie, welcher Prozess den Port nutzt
lsof -i :8080

# Stoppen Sie den Prozess oder ändern Sie den Port in docker-compose.yml
```

## 📚 Nützliche Befehle

### RAG-Suche testen:

```bash
python3 rag_import.py --search "Prüfungsvorbereitung"
```

### Ollama Modelle auflisten:

```bash
docker exec -it sid-ollama ollama list
```

### Datenbank-Sicherung:

```bash
docker exec sid-postgres pg_dump -U sid sid_db > backup.sql
```

### Datenbank wiederherstellen:

```bash
docker exec -i sid-postgres psql -U sid sid_db < backup.sql
```

## 🎯 Nächste Schritte

1. **Custom Frontend erstellen:** Implementieren Sie das LernyX-Design mit React
2. **Moodle Integration:** Aktivieren Sie Moodle mit `docker-compose --profile moodle up`
3. **Testing:** Führen Sie alle Tests durch
4. **Dokumentation:** Lesen Sie die README.md für weitere Informationen

## 📞 Support

Bei Problemen:
- Eröffnen Sie ein Issue auf GitHub: https://github.com/HerrWei/Lernyx/issues
- Prüfen Sie die Logs: `docker-compose logs -f`
- Lesen Sie die Dokumentation in den Markdown-Dateien

## 📄 Lizenz

Siehe LICENSE.txt für Details.

---

**Viel Erfolg mit LernyX Lernboard! 🚀**