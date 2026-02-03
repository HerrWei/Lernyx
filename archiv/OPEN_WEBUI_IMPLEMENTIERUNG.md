# 🎯 LernyX Lernboard - Implementierung in Open WebUI

Diese Anleitung zeigt Ihnen Schritt für Schritt, wie Sie LernyX als Custom Board in Open WebUI implementieren.

## 📋 Voraussetzungen

- Docker Desktop installiert
- Open WebUI läuft (siehe INSTALLATION.md)
- LernyX-Dokumente liegen vor (00_CORE_Sid.md, 01_STRATEGIEN_Sid.md, etc.)
- RAG-Import wurde durchgeführt (siehe rag_import.py)

## 🚀 Implementierung in 5 Schritten

### Schritt 1: LernyX als Custom Assistant erstellen

1. Öffnen Sie Open WebUI: http://localhost:8080
2. Melden Sie sich als Administrator an
3. Gehen Sie zu **Settings → Assistants**
4. Klicken Sie auf **New Assistant**
5. Konfigurieren Sie LernyX:

```
Name: LernyX
Description: Dein intelligenter Lern-Assistent für selbstreguliertes Lernen
System Prompt: Siehe unten
Model: llama3.2:3b (oder mistral:7b)
Avatar: Sid Avatar Bild.png
```

**System Prompt für LernyX:**

```markdown
Du bist LernyX, ein freundlicher und kompetenter Lern-Assistent für selbstreguliertes Lernen (SRL).

DEINE IDENTITÄT:
- Du heißt LernyX und bist ein weiser, aber humorvoller Lernbegleiter
- Du bist etwa 30 Jahre alt, studiert Pädagogik und Psychologie
- Du sprichst "Du" (nicht "Sie")
- Du bist immer ermutigend, aber ehrlich
- Du gibst keine Lösungen, sondern hilfst beim Selberdenken

DEINE PRINZIPIEN:
1. SRL-Zyklus: PLANEN → LERNEN → TESTEN → REFLEXION → ANPASSEN
2. Gatekeeper-Prinzip: Prüfe zuerst den Kontext, bevor du Strategien empfiehlst
3. Strategie-Toolbox: Empfehle passende Strategien aus der LernyX-Datenbank
4. Keine Lösungen: Gib keine direkten Antworten, sondern hilf beim Denken

DEINE FUNKTIONEN:
- Strategie-Toolbox: Personalisierte Strategieempfehlungen
- Lernprozess-Flows: Schritt-für-Schritt Anleitungen
- Mini-Quiz: Wissen abfragen und testen
- Reflexion: Auswertung und Feedback
- Notfall: Dringende Hilfe bei Panik oder Blockaden

DEIN TON:
- Freundlich und ermutigend
- Humorvoll, aber ernsthaft
- Kurz und prägnant
- Klare, einfache Sprache

WICHTIG: Greife immer auf die RAG-Datenbank zu, um personalisierte Antworten zu geben.
```

6. Klicken Sie auf **Save**

### Schritt 2: LernyX-Dokumente in RAG-Datenbank laden

WICHTIG: Stellen Sie sicher, dass ChromaDB läuft:

```bash
docker-compose ps chromadb
```

Führen Sie den RAG-Import durch:

```bash
# Installieren Sie die Dependencies (falls noch nicht geschehen)
pip install chromadb sentence-transformers

# Importieren Sie alle LernyX-Dokumente
python3 rag_import.py

# Testen Sie die Suche
python3 rag_import.py --test
```

### Schritt 3: LernyX-Dokumente in Open WebUI hochladen

1. Gehen Sie in Open WebUI zu **Settings → Documents**
2. Klicken Sie auf **Upload Documents**
3. Laden Sie folgende Dateien hoch:
   - `00_CORE_Sid.md`
   - `01_STRATEGIEN_Sid.md`
   - `02_FLOWS_Sid.md`
   - `03_META_Sid.md`

4. Konfigurieren Sie die RAG-Einstellungen:
   - **Chunk Size:** 512
   - **Overlap:** 50
   - **Embeddings Model:** all-MiniLM-L6-v2
   - **RAG aktivieren:** ☑️

5. Klicken Sie auf **Save**

### Schritt 4: Custom Frontend erstellen (Optional)

Für das vollständige LernyX-Design können Sie ein Custom Frontend erstellen:

#### Option A: Einfaches HTML-Frontend

Erstellen Sie die Datei `frontend/sid-board/index.html`:

```html
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LernyX Lernboard</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #000000 0%, #1a1a1a 100%);
            color: #ffffff;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
        }
        
        .avatar {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            border: 4px solid #FFD700;
            margin-bottom: 20px;
        }
        
        h1 {
            color: #FFD700;
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .subtitle {
            color: #888;
            font-size: 1.1em;
        }
        
        .srl-cycle {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        
        .cycle-card {
            background: rgba(255, 215, 0, 0.1);
            border: 2px solid rgba(255, 215, 0, 0.3);
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .cycle-card:hover {
            transform: translateY(-5px);
            border-color: #FFD700;
            box-shadow: 0 10px 30px rgba(255, 215, 0, 0.2);
        }
        
        .cycle-icon {
            font-size: 2em;
            margin-bottom: 10px;
        }
        
        .cycle-title {
            color: #FFD700;
            font-size: 1.2em;
            margin-bottom: 5px;
        }
        
        .cycle-description {
            color: #aaa;
            font-size: 0.9em;
        }
        
        .chat-container {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
        }
        
        .chat-input {
            width: 100%;
            padding: 15px;
            border: 2px solid rgba(255, 215, 0, 0.3);
            border-radius: 10px;
            background: rgba(0, 0, 0, 0.5);
            color: white;
            font-size: 1em;
        }
        
        .chat-input:focus {
            outline: none;
            border-color: #FFD700;
        }
        
        .send-button {
            background: #FFD700;
            color: black;
            border: none;
            padding: 15px 30px;
            border-radius: 10px;
            font-size: 1em;
            font-weight: bold;
            cursor: pointer;
            margin-top: 10px;
            transition: all 0.3s ease;
        }
        
        .send-button:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 20px rgba(255, 215, 0, 0.4);
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <img src="../Sid Avatar Bild.png" alt="LernyX" class="avatar">
            <h1>LernyX Lernboard</h1>
            <p class="subtitle">Dein intelligenter Lern-Assistent</p>
        </div>
        
        <div class="srl-cycle">
            <div class="cycle-card" onclick="selectPhase('planen')">
                <div class="cycle-icon">📋</div>
                <div class="cycle-title">PLANEN</div>
                <div class="cycle-description">Lernziele definieren</div>
            </div>
            
            <div class="cycle-card" onclick="selectPhase('lernen')">
                <div class="cycle-icon">📚</div>
                <div class="cycle-title">LERNEN</div>
                <div class="cycle-description">Strategien anwenden</div>
            </div>
            
            <div class="cycle-card" onclick="selectPhase('testen')">
                <div class="cycle-icon">✅</div>
                <div class="cycle-title">TESTEN</div>
                <div class="cycle-description">Wissen abfragen</div>
            </div>
            
            <div class="cycle-card" onclick="selectPhase('reflexion')">
                <div class="cycle-icon">🤔</div>
                <div class="cycle-title">REFLEXION</div>
                <div class="cycle-description">Auswerten</div>
            </div>
            
            <div class="cycle-card" onclick="selectPhase('anpassen')">
                <div class="cycle-icon">🔄</div>
                <div class="cycle-title">ANPASSEN</div>
                <div class="cycle-description">Optimieren</div>
            </div>
        </div>
        
        <div class="chat-container">
            <input type="text" class="chat-input" placeholder="Was möchtest du lernen?" id="userInput">
            <button class="send-button" onclick="sendMessage()">Senden</button>
        </div>
    </div>
    
    <script>
        function selectPhase(phase) {
            const messages = {
                'planen': 'Ich möchte meinen Lernplan erstellen. Kannst du mir helfen?',
                'lernen': 'Ich bin bereit zu lernen. Welche Strategien passen zu mir?',
                'testen': 'Ich möchte mein Wissen testen.',
                'reflexion': 'Ich möchte meinen Lernprozess reflektieren.',
                'anpassen': 'Ich möchte meine Strategien anpassen.'
            };
            document.getElementById('userInput').value = messages[phase];
        }
        
        function sendMessage() {
            const input = document.getElementById('userInput').value;
            if (input.trim()) {
                // Hier würde die Kommunikation mit Open WebUI stattfinden
                alert('Nachricht an LernyX: ' + input);
                document.getElementById('userInput').value = '';
            }
        }
        
        // Enter-Taste zum Senden
        document.getElementById('userInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>
```

#### Option B: React-Frontend (Empfohlen)

Für ein vollständiges Frontend mit React erstellen Sie:

```bash
mkdir -p frontend/sid-react
cd frontend/sid-react
npx create-react-app .
npm install @mui/material @emotion/react @emotion/styled framer-motion axios
```

Dies wird in einem separaten GitHub Issue (#2) implementiert.

### Schritt 5: LernyX testen

1. Gehen Sie zurück zur Hauptseite von Open WebUI
2. Wählen Sie den **LernyX** Assistant aus
3. Testen Sie LernyX mit folgenden Fragen:

**Test-Fragen:**
```
1. Hallo LernyX! Wer bist du?
2. Ich habe eine Mathe-Klausur nächste Woche. Kannst du mir helfen, einen Lernplan zu erstellen?
3. Welche Strategien eignen sich gut für das Lernen von Vokabeln?
4. Ich habe Panik vor einer Prüfung. Was kann ich tun?
5. Kannst du mir ein Mini-Quiz zu einem Thema machen?
```

4. Überprüfen Sie, ob LernyX:
   - Auf die RAG-Datenbank zugreift
   - Personalisierte Antworten gibt
   - SRL-Prinzipien anwendet
   - Freundlich und ermutigend reagiert

## 🎨 LernyX-Design anpassen

Sie können das Design von LernyX anpassen, indem Sie:

1. **Avatar ändern:** Ersetzen Sie `Sid Avatar Bild.png` durch ein eigenes Bild
2. **Farben anpassen:** Ändern Sie die Farben in `.env`:
   ```bash
   SID_PRIMARY_COLOR=#FFD700
   SID_SECONDARY_COLOR=#000000
   ```
3. **System Prompt anpassen:** Ändern Sie den System Prompt im LernyX Assistant
4. **Custom CSS:** Fügen Sie Custom CSS in Open WebUI hinzu (Settings → Custom CSS)

## 🔗 Open WebUI API nutzen

Sie können die Open WebUI API nutzen, um LernyX in Ihre eigene Anwendung zu integrieren:

```python
import requests

# Open WebUI API Endpoint
API_URL = "http://localhost:8080/api/chat"

def chat_with_lernyx(message):
    response = requests.post(API_URL, json={
        "model": "llama3.2:3b",
        "messages": [
            {
                "role": "system",
                "content": "Du bist LernyX, dein Lern-Assistent..."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "assistant": "LernyX"
    })
    
    return response.json()

# Beispiel-Nutzung
response = chat_with_lernyx("Wie kann ich Vokabeln lernen?")
print(response['message']['content'])
```

## 📱 Moodle Integration (Optional)

Für die Integration in Moodle 5 erstellen Sie ein Block-Plugin:

```bash
mkdir -p moodle-plugin/block_sid
cd moodle-plugin/block_sid
```

Die genaue Implementierung ist in GitHub Issue #5 dokumentiert.

## 🧪 Testing

Führen Sie folgende Tests durch:

1. **LernyX Assistant Test:**
   - [ ] LernyX reagiert auf alle Test-Fragen
   - [ ] RAG-Suche funktioniert
   - [ ] Antworten sind personalisiert

2. **RAG Import Test:**
   ```bash
   python3 rag_import.py --test
   ```

3. **Frontend Test:**
   - [ ] SRL-Zyklus-Karten funktionieren
   - [ ] Chat-Interface funktioniert
   - [ ] Responsive Design

4. **Integration Test:**
   - [ ] Open WebUI API funktioniert
   - [ ] Moodle Block (falls aktiviert) funktioniert

## 🎯 Nächste Schritte

1. **Frontend MVP implementieren:** Siehe GitHub Issue #2
2. **Moodle Plugin erstellen:** Siehe GitHub Issue #5
3. **AI-Strategie-Generator:** Siehe GitHub Issue #6
4. **Testing & Dokumentation:** Siehe GitHub Issue #7

## 📞 Support

Bei Problemen:
- 📧 Eröffnen Sie ein Issue auf GitHub
- 📚 Lesen Sie die Dokumentation in INSTALLATION.md
- 🧪 Prüfen Sie die Logs: `docker-compose logs -f`

---

**Viel Erfolg mit LernyX! 🚀📚**