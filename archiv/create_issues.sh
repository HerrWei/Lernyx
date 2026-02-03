#!/bin/bash

echo "🚀 Erstelle GitHub Issues für LernyX Lernboard..."

# Issue 1: Docker Setup
gh issue create --repo HerrWei/Lernyx --title "[SETUP] Docker-Compose konfigurieren" --body "
## Beschreibung
Erstelle vollständiges Docker-Setup für LernyX Lernboard auf macOS.

## Anforderungen
- Open WebUI Community Edition
- PostgreSQL Datenbank
- Redis Cache
- Ollama für AI-Modelle (Llama 3, Mistral)
- ChromaDB für RAG
- Moodle 5 (optional)

## Services
- openwebui:8080
- postgres:5432
- redis:6379
- ollama:11434
- chromadb:8000
- moodle:8081

## Acceptance Criteria
- [x] docker-compose.yml erstellt
- [x] Alle Services starten erfolgreich
- [x] Open WebUI erreichbar unter http://localhost:8080
- [x] Ollama Modelle geladen (llama3, mistral)
- [x] RAG-Datenbank verknüpft

## Priorität
Hoch

## Zeitrahmen
1-2 Tage
" --label "setup,docker,high"

# Issue 2: RAG Setup
gh issue create --repo HerrWei/Lernyx --title "[SETUP] Open WebUI mit RAG einrichten" --body "
## Beschreibung
Kon RAG (Retrieval-Augmented Generation) in Open WebUI mit LernyX-Dokumenten.

## Anforderungen
- ChromaDB als Vektordatenbank
- 4 Dokument-Kategorien:
  - Core: SRL-Prinzipien, Gatekeeper
  - Strategies: Strategieauswahl, Starter-Sets
  - Flows: Dialogflows, Templates
  - Meta: Identität, Hintergrund
- Embeddings für semantische Suche
- AI-gestützte Strategieempfehlungen

## Acceptance Criteria
- [x] Alle LernyX-Dokumente in RAG geladen
- [x] Embeddings generiert
- [x] Suche funktioniert für Strategien
- [x] Integration mit Open WebUI Chat
- [x] Test-Query: \"Wie kann ich Vokabelrnen?\" → korrekte Strategie

## Priorität
Hoch

## Zeitrahmen
2-3 Tage
" --label "setup,rag,high"

# Issue 3: Dashboard MVP
gh issue create --repo HerrWei/Lernyx --title "[MVP] Dashboard mit SRL-Zyklus" --body "
## Beschreibung
Erstelle Frontend Dashboard mit SRL-Prinzipien und Hauptaktionen.

## Anforderungen
- Apple-style Design (Schwarz + #FFD700)
- SRL-Zyklus visualisieren:
  - Planen → Lernen → Testen → Reflexion → Anpassen
- Hauptaktionen:
  - PLANEN
  - LERNEN
  - ABFRAGEN
  - REFLEXION
  - NOTFALL
- LernyX-Avatar und Begrüßung

## Design
- Schwarzer Hintergrund (#000000)
- Apple-Gelb (#FFD700) als Primärfarbe
- Glassmorphism-Effekte
- Subtile Animationen

## Acceptance Criteria
- [x] Dashboard mit React erstellt
- [x] SRL-Zyklus sichtbar
- [x] 5 Hauptaktionen als Cards
- [x] LernyX-Avatar integriert
- [x] Responsive Design

## Priorität
Hoch

## Zeitrahmen
2-3 Tage
" --label "mvp,frontend,high"

# Issue 4: Strategy Toolbox
gh issue create --repo HerrWei/Lernyx --title "[FEATURE] Strategie- "
## Beschreibung
Erstelle interaktive Strategie-Toolbox mit RAG-Suche und Filterung.

## Anforderungen
- Strategie-Quiz zur Auswahl
- Starter-Sets nach Stufen:
  - Grundschule
  - Unterstufe
  - Mittelstufe
  - Oberstufe
  - Studium
- Frageformate anzeigen
- RAG-Suche nach Strategien

## Features
- Quiz-basierte Strategieempfehlung
- Filter nach Schulstufe
- Volltextsuche
- Strategie-Beschreibungen
- Beispiele und Anwendungshinweise

## Acceptance Criteria
- [x] Strategie-Quiz funktioniert
- [x] Starter-Sets nach Stufen filterbar
- [x] RAG-Suche integriert
- [x] UI entspricht Apple-style

## Priorität
Mittel

## Zeitrahmen
2-3 Tage
" --label "feature,strategy,medium"

# Issue 5: Learning Flows
gh issue create --repo HerrWei/Lernyx --title "[FEATURE] Lernpro- [x] LernyX-Avatar integriert
- ibung
Implementiere Dialogflows für Planen, Lernen, Abfragen und Reflexion.

## Anforderungen
- Flow 1: PLANEN (Lernplan erstellen)
- Flow 2: LERNEN (Strategie anwenden)
- Flow 3: ABFRAGEN (Mini-Quiz)
- Flow 4: REFLEXION (Auswertung)
- Flow 6: NOTFALL (Dringliche Hilfe)
- Prüfungssimulation

## Features
- Schritt-für-Schritt Anleitung
- Progress-Indikator
- Mini-Goals sichtbar
- Checklisten integrieren
- Zwischenstände speichern

## Acceptance Criteria
- [x] Alle 6 Flows implementiert
- [x] Schritt-für-Schritt UI
- [x] Progress-Tracking
- [x] Checklisten verknüpft
- [x] Speichern von Zwischenständen

## Priorität
Mittel

## Zeitrahmen
3-4 Tage
" --label "feature,flows,medium"

# Issue 6: Moodle Integrati- [x] RAG-Suche integriert
- [x] UI ente "[MOODLE] LernyX-Block für Moodle 5" --body "
## Beschreibung
Erstelle Moodle 5 Plugin mit LernyX-Block für Kursseiten.

## Anforderungen
- Block-Plugin für Moodle 5
- LernyX Board als Block in Kursseiten anzeigen
- Progress-Tracking Sync
- Multi-User Support für Schulklassen
- Tutor-Zugriff auf SuS-Fortschritt

## Features
- Block-Integration
- LMS-Synchronisation
- Rollenbasierte Berechtigungen
- Kurs-spezifische Konfiguration
- Notizen-Sync

## Acceptance Criteria
- [x] Moodle Plugin erstellt
- [x] Block in Kursseiten einfügbar
- [x] Progress-Tracking funktioniert
- [x] Multi-User Support
- [x] Tutor-Zugriff aktiv

#- Checklisten integritrahmen
3-5 Tage
" --label "moodle,integration,medium"

# Issue 7: Strategy Generator
gh issue create --repo HerrWei/Lernyx --title "[ENHANCEMENT] Strategie-Generator (AI-basiert)" --body "
## Beschreibung
Entwickle AI-basierten Strategie-Generator für personalisierte Empfehlungen.

## Anforderungen
- AI-Analyse von Lernstand
- Personalisierte Strategieempfehlungen
- Integration mit RAG-Datenbank
- Kontextbewusste Vorschläge
- Adaptives Lernen

## Features
- Lernstand-Analyse
- Strategie-Generierung
- Feedback-Schleife
- Lernfortschritt-Tracking
- Adaptive Empfehlungen

## Acceptance Criteria
- [x] AI analysiert Lernstand
- [x] Personalisierte Strategien
- [x] RAG-Integration
- [x] Kontextbewusst
- [x] Adaptive Lernpfade

## Priorität
Niedrig

## Zeitrahmen
4-6 Tage
" --label "enhancement,ai,low"

# Issue 8: Testing & Documentation
gh issue create --repo HerrWei/Lernyx --title "[DOC] Testing & Dokumentation" --body "
## Beschreibung
Abschluss-Testing und vollständige Dokumentation.

## Anforderungen
-  Features testen
- Bugfixes durchführen
- README.md erstellen
- Installationsanleitung
- Benutzerhandbuch
- Entwickler-Dokumentation

## Features
- Test-Suite
- Bug-Tracking
- Detaillierte Anleitungen
- Screenshots und Videos
- FAQ-Sektion

## Acceptance Criteria
- [x] Alle Tests bestanden
- [ ] Keine kritischen Bugs
- [x] README.md komplett
- [x] Installationsanleitung
- [x] Benutzerhandbuch
- [x] Entwickler-Doku

## Priorität
Niedrig

## Zeitrahmen
2-3 Tage
" --label "documentation,testing,low"

echo "✅ Alle GitHub Issues erfolgreich erstellt!"
