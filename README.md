# Robot Framework Niki 🤖

Ein interaktives Lernspiel für Robot Framework, inspiriert von "Niki der Roboter". Lerne programmieren, indem du einen virtuellen Roboter durch verschiedene Levels steuerst!

## 🎯 Spielkonzept

Robot Framework Niki ist ein pädagogisches Spiel, das die Grundlagen der Programmierung und des Robot Frameworks auf spielerische Weise vermittelt. Spieler verwenden Robot Framework Keywords, um einen Roboter durch verschiedene Levels zu navigieren, Gegenstände zu sammeln und Rätsel zu lösen.

## ✨ Features

- **6 Roboter-Keywords**: `Gehe Vor`, `Drehe Links`, `Hebe Gegenstand Auf`, `Lege Gegenstand Ab`, `Schiebe Hindernis`, `Ziehe Hindernis`
- **Pygame-basierte Visualisierung**: Pixel Art im Retro-Stil mit imbus-Branding
- **JSON-Level-Format**: Einfach erstellbare und austauschbare Level
- **Robot Framework Integration**: Echte RF-Tests als Lösungen
- **Cross-Platform**: Läuft auf Windows, macOS und Linux
- **Level-Editor** (geplant): Drag & Drop Interface für eigene Level

## 🚀 Installation

### Aus dem Repository

```bash
git clone https://github.com/imbus/robot-framework-niki.git
cd robot-framework-niki
pip install -e .
```

### Abhängigkeiten

- Python 3.8+
- Robot Framework 4.0+
- Pygame 2.0+

## 🎮 Erste Schritte

### 1. Level laden und spielen

```robot
*** Settings ***
Library    robot_framework_niki.robot_library

*** Test Cases ***
Mein erstes Level
    Lade Level    level01.json
    Zeige Spielfeld
    Gehe Vor
    Drehe Links
    Gehe Vor
    Prüfe Position    2    3
```

### 2. Verfügbare Keywords

| Keyword | Beschreibung |
|---------|--------------|
| `Lade Level` | Lädt ein Level aus einer JSON-Datei |
| `Gehe Vor` | Bewegt den Roboter ein Feld vorwärts |
| `Drehe Links` | Dreht den Roboter um 90° nach links |
| `Hebe Gegenstand Auf` | Sammelt einen Gegenstand |
| `Lege Gegenstand Ab` | Legt einen Gegenstand ab |
| `Schiebe Hindernis` | Schiebt ein Hindernis weg |
| `Ziehe Hindernis` | Zieht ein Hindernis heran |
| `Zeige Spielfeld` | Öffnet das Spielfeld-Fenster |
| `Prüfe Position` | Prüft die Roboter-Position |
| `Prüfe Richtung` | Prüft die Blickrichtung |
| `Prüfe Inventar` | Prüft das Inventar |

### 3. Beispiel ausführen

```bash
cd examples
robot test_levels.robot
```

## 📂 Projektstruktur

```
robot-framework-niki/
├── robot_framework_niki/
│   ├── __init__.py           # Package-Definition
│   ├── game_engine.py        # Pygame-basierte Spiel-Engine
│   ├── robot_library.py      # Robot Framework Library
│   └── level_editor.py       # Level-Editor (geplant)
├── levels/
│   ├── level01.json         # Einführungslevel
│   └── level02.json         # Sammel-Level
├── examples/
│   └── test_levels.robot    # Beispiel Robot Framework Tests
├── assets/                  # Grafiken und Sounds (geplant)
├── tests/                   # Unit Tests
└── docs/                    # Dokumentation
```

## 🎨 Level-Format

Level werden im JSON-Format definiert:

```json
{
  "metadata": {
    "name": "Level Name",
    "description": "Beschreibung des Levels",
    "difficulty": "Anfänger",
    "learning_objectives": ["Ziel 1", "Ziel 2"]
  },
  "level": {
    "width": 10,
    "height": 8,
    "robot_start": {"x": 1, "y": 6, "direction": "NORTH"},
    "goal": {"x": 8, "y": 1},
    "walls": [{"x": 3, "y": 3}],
    "items": [{"x": 5, "y": 2, "type": "crystal"}],
    "obstacles": [{"x": 4, "y": 4, "type": "pushable"}]
  }
}
```

## 🎯 Lernziele

Das Spiel vermittelt:

- **Grundlagen der Programmierung**: Sequenzen, Wiederholungen, Bedingungen
- **Robot Framework Syntax**: Keywords, Test Cases, Test Suites
- **Algorithmisches Denken**: Problemzerlegung, Pfadfindung
- **Debugging**: Fehleranalyse und -behebung
- **Testautomatisierung**: Strukturiertes Testen mit Robot Framework

## 🔧 Entwicklung

### Setup Development Environment

```bash
git clone https://github.com/imbus/robot-framework-niki.git
cd robot-framework-niki
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# oder .venv\Scripts\activate  # Windows
pip install -e ".[dev]"
```

### Tests ausführen

```bash
pytest tests/
robot examples/
```

### Code-Style

```bash
black robot_framework_niki/
flake8 robot_framework_niki/
mypy robot_framework_niki/
```

## 🤝 Beitragen

Beiträge sind willkommen! Siehe [CONTRIBUTING.md](CONTRIBUTING.md) für Details.

1. Fork das Repository
2. Erstelle einen Feature Branch (`git checkout -b feature/amazing-feature`)
3. Commit deine Änderungen (`git commit -m 'Add amazing feature'`)
4. Push zum Branch (`git push origin feature/amazing-feature`)
5. Öffne einen Pull Request

## 📝 Lizenz

Dieses Projekt steht unter der **EUPL v1.2** (European Union Public Licence). 

### 🇪🇺 Warum EUPL?
- **Vollständig Open Source** - Freie Nutzung für Bildung und Entwicklung
- **Copyleft-Schutz** - Verbesserungen bleiben der Community erhalten  
- **EU-Rechtskonform** - Speziell für europäische Projekte entwickelt
- **Kompatibel** - Arbeitet mit Apache 2.0, LGPL und anderen Lizenzen zusammen

### 📄 Lizenz-Details
- **Hauptlizenz**: [EUPL v1.2](LICENSE)
- **Copyright**: (c) 2024 noordsestern
- **Lizenz-URL**: https://joinup.ec.europa.eu/software/page/eupl

### 🔗 Abhängigkeiten
- **Robot Framework**: Apache 2.0 License ✅
- **Pygame**: LGPL License ✅  
- **Python**: PSF License ✅

Alle Abhängigkeiten sind vollständig kompatibel mit EUPL v1.2.

## 🏢 Über das Projekt

Robot Framework Niki ist ein Open Source Bildungsprojekt, das die Grundlagen der Programmierung mit Robot Framework auf spielerische Weise vermittelt.

## 🎮 Credits

- Inspiriert von "Niki der Roboter" 
- Entwickelt mit ❤️ für die Robot Framework Community
- Pixel Art Design im Retro-Stil
- Educational Gaming für Programmierlernende

---

**Viel Spaß beim Programmieren lernen mit Robot Framework Niki! 🤖✨**
