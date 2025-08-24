*** Settings ***
Documentation    Beispiel-Tests für Robot Framework Niki
Library          ../robot_framework_niki/robot_library.py    WITH NAME    RobotNiki

*** Test Cases ***
Löse Level 1 - Erste Schritte
    [Documentation]    Einfache Navigation zum Ziel
    [Tags]             anfänger    navigation
    
    # Level laden und Spielfeld anzeigen
    RobotNiki.Lade Level    level01.json
    RobotNiki.Zeige Spielfeld
    
    # Prüfe Startposition
    RobotNiki.Prüfe Position    1    4
    RobotNiki.Prüfe Richtung    EAST
    
    # Navigiere zum Ziel
    Gehe Vor          # x=2, y=4
    Gehe Vor          # x=3, y=4 (vor der Wand)
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=3, y=3 (Wand! Sollte nicht gehen)
    Drehe Links       # Richtung: WEST  
    Gehe Vor          # x=2, y=4
    Drehe Links       # Richtung: SOUTH
    Gehe Vor          # x=2, y=5
    Gehe Vor          # x=2, y=6 (Rand erreicht)
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=3, y=6
    Gehe Vor          # x=4, y=6
    Gehe Vor          # x=5, y=6
    Gehe Vor          # x=6, y=6
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=6, y=5
    Gehe Vor          # x=6, y=4
    Gehe Vor          # x=6, y=3
    Gehe Vor          # x=6, y=2
    Gehe Vor          # x=6, y=1 (Ziel erreicht!)
    
    # Prüfe Endposition
    Prüfe Position    6    1
    Log    ✅ Level 1 erfolgreich abgeschlossen!

Löse Level 2 - Sammle Kristalle
    [Documentation]    Sammle alle Kristalle und gehe zum Ziel
    [Tags]             leicht    sammeln
    
    # Level laden
    Lade Level    level02.json
    Zeige Spielfeld
    
    # Prüfe Startposition
    Prüfe Position    1    6
    Prüfe Richtung    NORTH
    Prüfe Inventar    0
    
    # Sammle ersten Kristall bei (1,3)
    Gehe Vor          # x=1, y=5
    Gehe Vor          # x=1, y=4
    Gehe Vor          # x=1, y=3
    Hebe Gegenstand Auf
    Prüfe Inventar    1
    
    # Gehe zum zweiten Kristall bei (4,2)
    Drehe Links       # Richtung: WEST (geht nicht, am Rand)
    Drehe Links       # Richtung: SOUTH  
    Gehe Vor          # x=1, y=4
    Gehe Vor          # x=1, y=5
    Gehe Vor          # x=1, y=6
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=2, y=6
    Gehe Vor          # x=3, y=6
    Gehe Vor          # x=4, y=6
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=4, y=5 (Wand! Geht nicht)
    Drehe Links       # Richtung: WEST
    Gehe Vor          # x=3, y=6
    Drehe Links       # Richtung: SOUTH
    Gehe Vor          # x=3, y=7 (falls möglich)
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=4, y=7
    Gehe Vor          # x=5, y=7
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=5, y=6
    Drehe Links       # Richtung: WEST
    Gehe Vor          # x=4, y=6
    Drehe Links       # Richtung: SOUTH
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=5, y=6
    Gehe Vor          # x=6, y=6
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=6, y=5 (Wand!)
    # Alternativer Weg über unten
    Drehe Links       # Richtung: WEST
    Gehe Vor          # x=5, y=6
    Gehe Vor          # x=4, y=6  
    Gehe Vor          # x=3, y=6
    Gehe Vor          # x=2, y=6
    Gehe Vor          # x=1, y=6
    Drehe Links       # Richtung: SOUTH
    Gehe Vor          # x=1, y=7
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=2, y=7
    Gehe Vor          # x=3, y=7
    Gehe Vor          # x=4, y=7
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=4, y=6
    Gehe Vor          # x=4, y=5 (Wand)
    Gehe Vor          # x=4, y=4
    Gehe Vor          # x=4, y=3  
    Gehe Vor          # x=4, y=2
    Hebe Gegenstand Auf
    Prüfe Inventar    2
    
    # Sammle dritten Kristall bei (7,6)
    Drehe Links       # Richtung: WEST
    Gehe Vor          # x=3, y=2
    Gehe Vor          # x=2, y=2
    Gehe Vor          # x=1, y=2
    Drehe Links       # Richtung: SOUTH
    Gehe Vor          # x=1, y=3
    Gehe Vor          # x=1, y=4
    Gehe Vor          # x=1, y=5
    Gehe Vor          # x=1, y=6
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=2, y=6
    Gehe Vor          # x=3, y=6
    Gehe Vor          # x=4, y=6
    Gehe Vor          # x=5, y=6
    Gehe Vor          # x=6, y=6
    Gehe Vor          # x=7, y=6
    Hebe Gegenstand Auf
    Prüfe Inventar    3
    
    # Gehe zum Ziel bei (8,1)
    Drehe Links       # Richtung: NORTH
    Gehe Vor          # x=7, y=5
    Gehe Vor          # x=7, y=4
    Gehe Vor          # x=7, y=3
    Gehe Vor          # x=7, y=2
    Gehe Vor          # x=7, y=1
    Drehe Links       # Richtung: WEST
    Drehe Links       # Richtung: SOUTH
    Drehe Links       # Richtung: EAST
    Gehe Vor          # x=8, y=1 (Ziel erreicht!)
    
    # Prüfe Endposition
    Prüfe Position    8    1
    Prüfe Inventar    3
    Log    ✅ Level 2 erfolgreich abgeschlossen!

*** Keywords ***
Zeige Aktuellen Status
    [Documentation]    Hilfskeyword um den aktuellen Spielzustand anzuzeigen
    ${state}=    Hole Spielzustand
    Log    Aktueller Status: ${state}
