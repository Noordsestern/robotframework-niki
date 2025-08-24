*** Settings ***
Documentation    Ziel-Erreichungs-Demo für Robot Framework Niki
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Ziel Erreichen Demo
    [Documentation]    Zeigt wie das Ziel-System funktioniert
    [Tags]             demo    goal    visual
    
    # Level laden
    Lade Level    level01.json
    Log    🎮 Level 1 geladen - Ziel bei (6,1)
    
    # Aktiviere Live-Visualisierung
    Aktiviere Live Visualisierung
    Zeige Spielfeld
    
    # Prüfe dass Ziel noch nicht erreicht ist
    ${erreicht}=    Ist Ziel Erreicht
    Should Be Equal    ${erreicht}    ${False}
    
    # Navigiere zum Ziel - Start (1,4) -> Ziel (6,1)
    Log    🎯 Navigiere zum sichtbaren grünen Stern-Ziel...
    
    # Einfache Route: Rechts bis x=6, dann hoch bis y=1
    Gehe Vor          # (2,4) - nach Osten
    Gehe Vor          # (3,4)
    Gehe Vor          # (4,4)
    Gehe Vor          # (5,4)
    Gehe Vor          # (6,4) - richtige X-Position erreicht
    
    # Drehe nach Norden um nach oben zu gehen
    Drehe Links       # Jetzt Richtung NORTH
    
    # Gehe nach oben zum Ziel
    Gehe Vor          # (6,3)
    Gehe Vor          # (6,2)
    Gehe Vor          # (6,1) - ZIEL ERREICHT!
    
    # Prüfe Ziel-Erreichung
    Prüfe Ziel Erreicht
    
    # Zeige finales Spielfeld
    Log    🎯 Ziel erreicht! Zeige finales Spielfeld...
    Sleep    2s       # Länger anzeigen für Erfolg
    
    Deaktiviere Live Visualisierung
    
    Log    ✅ Ziel erfolgreich erreicht!

Kurzer Ziel Test
    [Documentation]    Schneller Test des Ziel-Systems
    [Tags]             test    goal
    
    # Level laden
    Lade Level    level02.json
    
    # Prüfe initiale Position
    Prüfe Position    1    6
    
    # Prüfe dass Ziel nicht erreicht ist
    ${erreicht}=    Ist Ziel Erreicht
    Should Be Equal    ${erreicht}    ${False}
    
    # Teleportiere zum Ziel (für Test-Zwecke)
    # Gehe direkt dorthin in mehreren Schritten
    # ... (vereinfachte Navigation)
    
    Log    🎯 Ziel bei Level 2: (8,1) - Das grüne Stern-Feld zeigt das Ziel!

Zeige Alle Level Ziele
    [Documentation]    Zeigt die Ziele aller verfügbaren Level
    [Tags]             visual    overview
    
    # Level 1 Ziel
    Log    📍 Level 1 Ziel-Anzeige:
    Lade Level    level01.json
    Zeige Spielfeld
    Log    🎯 Level 1: Ziel bei (6,1) - Der grüne Stern zeigt das Ziel!
    
    # Level 2 Ziel
    Log    📍 Level 2 Ziel-Anzeige:
    Lade Level    level02.json  
    Zeige Spielfeld
    Log    🎯 Level 2: Ziel bei (8,1) - Der grüne Stern zeigt das Ziel!
    
    Log    ✅ Alle Level haben jetzt sichtbare Ziele!
