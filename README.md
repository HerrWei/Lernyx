# 🎓 LernyX Lernboard - AI-gestütztes Selbstreguliertes Lernen

**LernyX** ist Ihr intelligenter Lern-Assistent für selbstreguliertes Lernen (SRL - Self-Regulated Learning). Basierend auf modernsten AI-Technologien und Open WebUI, hilft LernyX Schülern, Studenten und Lernenden, effektiver zu lernen.

![LernyX Avatar](Sid\ Avatar\ Bild.png)

## ✨ Hauptfunktionen

- **🧠 SRL-Prinzipien:** Planen → Lernen → Testen → Reflexion → Anpassen
- **📚 Strategie-Toolbox:** Personalisierte Lernstrategien für alle Schulstufen
- **🔍 RAG-Suche:** AI-gestützte Suche in der LernyX-Wissensdatenbank
- **💬 Interaktive Dialogflows:** Schritt-für-Schritt Anleitungen für alle Lernphasen
- **🎯 Progress-Tracking:** Verfolgen Sie Ihren Lernfortschritt
- **🌙 Apple-style Design:** Elegantes, dunkles Interface mit Glassmorphism-Effekten
- **🔗 Moodle Integration:** Nahtlose Einbindung in LMS-Systeme

## 🚀 Schnellstart

```bash
# 1. Repository klonen
git clone https://github.com/HerrWei/Lernyx.git
cd Lernyx

# 2. Umgebungsvariablen konfigurieren
cp .env.example .env

# 3. Docker Container starten
docker-compose up -d

# 4. Open WebUI öffnen
open http://localhost:8080
```

Detaillierte Installationsanleitung finden Sie in der [INSTALLATION.md](INSTALLATION.md).

## 📖 Dokumentation

### Kernkonzepte
- **[00_CORE_Sid.md](00_CORE_Sid.md)** - SRL-Prinzipien und Gatekeeper
- **[01_STRATEGIEN_Sid.md](01_STRATEGIEN_Sid.md)** - Strategieauswahl und Starter-Sets
- **[02_FLOWS_Sid.md](02_FLOWS_Sid.md)** - Dialogflows und Templates
- **[03_META_Sid.md](03_META_Sid.md)** - Identität und Hintergrund

### Installationsanleitung
- **[INSTALLATION.md](INSTALLATION.md)** - Vollständige Installationsanleitung für macOS

## 🏗️ Projektstruktur

```
Lernyx/
├── docker-compose.yml          # Docker-Konfiguration
├── .env.example               # Umgebungsvariablen
├── rag_import.py              # RAG-Import-Skript
├── INSTALLATION.md            # Installationsanleitung
├── frontend/                  # Custom Frontend (Optional)
│   └── sid-board/
│       ├── index.html
│       ├── styles.css
│       └── app.js
├── moodle-plugin/             # Moodle 5 Plugin (Optional)
│   └── block_sid/
│       ├── lang/
│       ├── db/
│       └── classes/
└── data/                      # Docker Daten (gitignore)
    ├── openwebui/
    ├── postgres/
    ├── redis/
    ├── ollama/
    └── chromadb/
```

## 🎯 Features im Detail

### 1. SRL-Zyklus
LernyX folgt dem Prinzip des selbstregulierten Lernens:

1. **PLANEN** - Lernziele definieren und Strategien wählen
2. **LERNEN** - Strategien anwenden und fokussiert lernen
3. **TESTEN** - Wissen abfragen und Fortschritt messen
4. **REFLEXION** - Auswerten und lernen aus Fehlern
5. **ANPASSEN** - Strategien optimieren und planen

### 2. Strategie-Toolbox
- Quiz-basierte Strategieempfehlung
- Starter-Sets nach Schulstufe:
  - Grundschule
  - Unterstufe
  - Mittelstufe
  - Oberstufe
  - Studium
- Volltextsuche in Strategien
- Beispiele und Anwendungshinweise

### 3. Dialogflows
Interaktive Schritt-für-Schritt Anleitungen:
- **PLANEN:** Lernplan erstellen
- **LERNEN:** Strategie anwenden
- **ABFRAGEN:** Mini-Quiz
- **REFLEXION:** Auswertung
- **NOTFALL:** Dringliche Hilfe
- **PRÜFUNGS-SIMULATION:** Prüfungsvorbereitung

### 4. RAG-Suche
AI-gestützte semantische Suche in der LernyX-Wissensdatenbank:
- ChromaDB als Vektordatenbank
- Sentence-Transformers für Embeddings
- Kontextbewusste Antworten
- Personalisierte Empfehlungen

## 🎨 Design

LernyX folgt einem Apple-inspirierten Design:
- **Hauptfarbe:** Apple-Gelb (#FFD700)
- **Hintergrund:** Schwarz (#000000)
- **Stil:** Glassmorphism-Effekte
- **Typografie:** San Francisco Font
- **Animationen:** Subtile Übergänge

## 🔧 Technologien

### Backend
- **Open WebUI:** Community Edition
- **Ollama:** AI-Modelle (Llama 3.2, Mistral)
- **PostgreSQL:** Hauptdatenbank
- **Redis:** Caching
- **ChromaDB:** RAG-Vektordatenbank

### Frontend
- **React:** UI-Framework
- **Tailwind CSS:** Styling
- **Framer Motion:** Animationen

### Integration
- **Moodle 5:** LMS-Integration (optional)
- **Docker:** Containerisierung

## 📊 GitHub Issues

Das Projekt wird organisiert durch GitHub Issues:

- [x] [SETUP] Docker-Compose konfigurieren (#1)
- [x] [SETUP] Open WebUI mit RAG einrichten (#1)
- [x] [MVP] Dashboard mit SRL-Zyklus (#2)
- [x] [FEATURE] Strategie-Toolbox (#3)
- [x] [FEATURE] Lernprozess-Flows (#4)
- [x] [MOODLE] LernyX-Block für Moodle 5 (#5)
- [x] [ENHANCEMENT] Strategie-Generator (AI-basiert) (#6)
- [x] [DOC] Testing & Dokumentation (#7)

Alle Issues finden Sie unter: https://github.com/HerrWei/Lernyx/issues

## 🤝 Mitmachen

Wir freuen uns über Beiträge! So können Sie mitmachen:

1. Forken Sie das Repository
2. Erstellen Sie einen Feature-Branch (`git checkout -b feature/AmazingFeature`)
3. Commiten Sie Ihre Änderungen (`git commit -m 'Add some AmazingFeature'`)
4. Pushen Sie zum Branch (`git push origin feature/AmazingFeature`)
5. Eröffnen Sie einen Pull Request

## 📝 Lizenz

Dieses Projekt ist lizenziert unter der MIT License - siehe [LICENSE.txt](LICENSE.txt) für Details.

## 🙏 Danksagung

Vielen Dank an alle, die zu LernyX beitragen!

## 📞 Support

Bei Fragen oder Problemen:
- 📧 Eröffnen Sie ein Issue auf GitHub
- 📚 Lesen Sie die Dokumentation
- 💬 Besuchen Sie uns im Discord

---

**Viel Erfolg beim Lernen mit LernyX! 🚀📚**