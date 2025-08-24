*** Settings ***
Documentation    Komplette Demo von Robot Framework Niki mit visueller Darstellung
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Vollständige Level 1 Demo mit Visualisierung
    [Documentation]    Löse Level 1 komplett mit Spielfeld-Anzeige
    [Tags]             demo    visual    level1
    
    # Level laden und Spielfeld anzeigen
    Lade Level    level01.json
    Log    🎮 Level 1 geladen: Navigiere zum Ziel bei (6,1)
    
    # Zeige initiales Spielfeld
    Zeige Spielfeld
    
    # Aktiviere Live-Visualisierung für Navigation
    Aktiviere Live Visualisierung
    
    # Starte bei (1,4) Richtung EAST
    Prüfe Position    1    4
    Prüfe Richtung    EAST
    
    # Navigiere zum Ziel - Umgehe die Wände
    Log    🎯 Starte Navigation zum Ziel mit Live-Updates...
    
    # Gehe erst nach rechts
    Gehe Vor          # (2,4)
    Gehe Vor          # (3,4) - vor der Wand
    
    # Kann nicht weiter nach rechts wegen Wand bei (3,3)
    # Gehe um die Wand herum
    Drehe Links       # NORTH
    Gehe Vor          # (3,3) - hier ist eine Wand! Sollte nicht gehen
    
    # Prüfe ob wir an der Wand gestoppt wurden
    Prüfe Position    3    4  # Sollten noch bei (3,4) sein
    
    # Alternative Route: Gehe nach unten und dann rum
    Drehe Links       # WEST
    Gehe Vor          # (2,4)
    Drehe Links       # SOUTH  
    Gehe Vor          # (2,5)
    Gehe Vor          # (2,6)
    Drehe Links       # EAST
    Gehe Vor          # (3,6)
    Gehe Vor          # (4,6)
    Gehe Vor          # (5,6)
    Gehe Vor          # (6,6)
    
    # Jetzt nach oben zum Ziel
    Drehe Links       # NORTH
    Gehe Vor          # (6,5)
    Gehe Vor          # (6,4)
    Gehe Vor          # (6,3)
    Gehe Vor          # (6,2)
    Gehe Vor          # (6,1) - Ziel erreicht!
    
    # Prüfe Zielposition
    Prüfe Position    6    0
    
    # Deaktiviere Live-Visualisierung
    Deaktiviere Live Visualisierung
    
    Log    ✅ Level 1 erfolgreich abgeschlossen! Roboter hat das Ziel erreicht.

Level 2 Demo - Kristall sammeln
    [Documentation]    Sammle einen Kristall in Level 2
    [Tags]             demo    items    level2
    
    # Level laden
    Lade Level    level02.json
    Log    💎 Level 2 geladen: Sammle Kristalle!
    
    # Zeige initiales Level
    Zeige Spielfeld
    
    # Aktiviere Live-Visualisierung
    Aktiviere Live Visualisierung
    
    # Prüfe Start
    Prüfe Position    1    6
    Prüfe Richtung    NORTH
    Prüfe Inventar    0
    
    # Gehe zum ersten Kristall bei (1,3)
    Log    🎯 Gehe zum ersten Kristall bei (1,3)...
    Gehe Vor          # (1,5)
    Gehe Vor          # (1,4) 
    Gehe Vor          # (1,3)
    
    # Kristall aufheben
    Hebe Gegenstand Auf
    Prüfe Inventar    1
    
    # Deaktiviere Live-Visualisierung
    Deaktiviere Live Visualisierung
    
    Log    💎 Kristall erfolgreich gesammelt!
    
    # Zeige finalen Zustand
    ${state}=    Hole Spielzustand
    Log    📊 Spielzustand: ${state}
    
    Log    ✅ Level 2 Demo erfolgreich abgeschlossen!

Robot Framework Niki Funktionstest
    [Documentation]    Teste alle verfügbaren Keywords
    [Tags]             test    complete
    
    # Level laden
    Lade Level    level01.json
    
    # Teste alle Bewegungs-Keywords
    Log    🤖 Teste Bewegungs-Keywords...
    Gehe Vor
    Drehe Links
    Drehe Links
    Drehe Links
    Drehe Links    # Zurück zu EAST
    
    # Teste Prüf-Keywords
    Log    ✅ Teste Prüf-Keywords...
    Prüfe Position    2    4
    Prüfe Richtung    EAST
    Prüfe Inventar    0
    
    # Teste Spielzustand
    Log    📊 Teste Spielzustand-Keyword...
    ${state}=    Hole Spielzustand
    Should Contain    ${state}    robot_position
    Should Contain    ${state}    robot_direction
    Should Contain    ${state}    inventory
    
    Log    ✅ Alle Keywords funktionieren korrekt!
