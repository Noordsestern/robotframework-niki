*** Settings ***
Documentation    Live-Visualisierung Demo für Robot Framework Niki
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Live Visualisierung Demo
    [Documentation]    Demonstriert die Live-Aktualisierung des Spielfelds
    [Tags]             visual    live    demo
    
    # Level laden
    Lade Level    level01.json
    Log    🎮 Level 1 geladen
    
    # Zeige initiales Spielfeld
    Zeige Spielfeld
    
    # Aktiviere Live-Visualisierung
    Aktiviere Live Visualisierung
    
    # Jetzt wird das Spielfeld nach jeder Bewegung aktualisiert
    Log    🎯 Starte Live-Navigation...
    
    # Erste Bewegungen mit Live-Update
    Gehe Vor          # Bildschirm wird automatisch aktualisiert
    Sleep    1s       # Pause für bessere Sichtbarkeit
    
    Gehe Vor          # Nächste Bewegung mit Update
    Sleep    1s
    
    Drehe Links       # Drehung mit Update  
    Sleep    1s
    
    Gehe Vor          # Bewegung nach Norden
    Sleep    1s
    
    # Deaktiviere Live-Visualisierung
    Deaktiviere Live Visualisierung
    
    # Weitere Bewegungen ohne automatisches Update
    Log    🎯 Bewegungen ohne Live-Update...
    Gehe Vor
    Drehe Links
    Gehe Vor
    
    # Manuelles Update
    Log    🔄 Manuelles Spielfeld-Update...
    Aktualisiere Spielfeld
    
    Log    ✅ Live-Visualisierung Demo abgeschlossen!

Sammeln mit Live Visualisierung
    [Documentation]    Zeigt Item-Sammlung mit Live-Updates
    [Tags]             visual    items    live
    
    # Level 2 laden
    Lade Level    level02.json
    
    # Live-Modus aktivieren
    Aktiviere Live Visualisierung
    Zeige Spielfeld
    
    Log    💎 Gehe zum ersten Kristall mit Live-Updates...
    
    # Zum ersten Kristall navigieren
    Gehe Vor          # (1,5) - Live-Update
    Sleep    1s
    
    Gehe Vor          # (1,4) - Live-Update
    Sleep    1s
    
    Gehe Vor          # (1,3) - Live-Update
    Sleep    1s
    
    # Kristall aufheben
    Log    💎 Hebe Kristall auf...
    Hebe Gegenstand Auf    # Live-Update zeigt verschwundenen Kristall
    Sleep    2s       # Länger warten um Änderung zu sehen
    
    # Inventar prüfen
    Prüfe Inventar    1
    
    # Deaktiviere Live-Modus
    Deaktiviere Live Visualisierung
    
    Log    ✅ Sammeln mit Live-Visualisierung erfolgreich!
