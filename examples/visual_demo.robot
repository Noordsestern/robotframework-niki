*** Settings ***
Documentation    Visualisierungs-Demo für Robot Framework Niki
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Teste Spielfeld Visualisierung
    [Documentation]    Zeige das Spielfeld für beide Level
    [Tags]             visual    demo
    
    # Level 1 Visualisierung
    Log    🎮 Lade und zeige Level 1...
    Lade Level    level01.json
    Zeige Spielfeld
    
    # Bewege Roboter ein bisschen
    Gehe Vor
    Drehe Links
    Gehe Vor
    
    # Zeige aktualisiertes Spielfeld
    Log    🎮 Zeige Level 1 nach Bewegung...
    Zeige Spielfeld
    
    Log    ✅ Level 1 Visualisierung abgeschlossen

Teste Level 2 mit Items
    [Documentation]    Zeige Level 2 mit Kristall-Sammlung
    [Tags]             visual    items
    
    # Level 2 Visualisierung  
    Log    🎮 Lade und zeige Level 2...
    Lade Level    level02.json
    Zeige Spielfeld
    
    # Gehe zum ersten Kristall
    Gehe Vor
    Gehe Vor  
    Gehe Vor
    
    # Zeige Position vor Kristall
    Log    🎮 Zeige Position vor Kristall...
    Zeige Spielfeld
    
    # Kristall aufheben
    Hebe Gegenstand Auf
    
    # Zeige nach dem Aufheben
    Log    🎮 Zeige nach Kristall-Aufheben...
    Zeige Spielfeld
    
    Log    ✅ Level 2 Visualisierung abgeschlossen

*** Keywords ***
Interaktives Spiel Demo
    [Documentation]    Startet interaktives Spiel (nur für manuelle Tests)
    Log    🎮 Starte interaktives Spiel...
    Starte Interaktives Spiel
    Log    ✅ Interaktives Spiel beendet
