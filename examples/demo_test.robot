*** Settings ***
Documentation    Demo für Robot Framework Niki mit Items
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Einfacher Level Test
    [Documentation]    Teste die Grundfunktionen der Niki Library
    [Tags]             demo    basic
    
    # Level laden
    Lade Level    level01.json
    Zeige Spielfeld
    Aktiviere Live Visualisierung
    
    # Prüfe Startposition
    Prüfe Position    1    4
    Prüfe Richtung    EAST
    Prüfe Inventar    0
    
    # Einfache Bewegung
    Gehe Vor
    Gehe Vor
    Gehe Vor
    Gehe Vor
    Gehe Vor
    
    Drehe Links
    Prüfe Richtung    NORTH
    
    Gehe Vor
    Gehe Vor
    Gehe Vor
    Prüfe Position    6    1
    
    # Status ausgeben
    ${state}=    Hole Spielzustand
    Log    Aktueller Zustand: ${state}
    
    Log    ✅ Test erfolgreich abgeschlossen!
