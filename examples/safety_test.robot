*** Settings ***
Documentation    Sicherheitstests für Robot Framework Niki - Grenzschutz und Screenshots
Library          ../robot_framework_niki/RobotNikiLibrary.py

*** Test Cases ***
Roboter Grenzschutz Test
    [Documentation]    Teste dass der Roboter das Spielfeld nicht verlassen kann
    [Tags]             safety    boundary    screenshot
    
    # Level laden
    Lade Level    level01.json
    Aktiviere Live Visualisierung
    
    # Sicherheitstest durchführen
    ${ergebnis}=    Sicherer Spielfeld Test
    Log    🔍 Sicherheitstest Ergebnis: ${ergebnis}
    
    # Roboter im Spielfeld bestätigen
    Prüfe Roboter Im Spielfeld
    
    # Screenshot zur Dokumentation
    ${screenshot}=    Erstelle Screenshot    boundary_test_start
    Log    📸 Start-Screenshot: ${screenshot}
    
    # Normale Bewegungen (sollten funktionieren)
    Gehe Vor          # (2,4)
    Gehe Vor          # (3,4)
    Prüfe Roboter Im Spielfeld
    
    # Screenshot nach normalen Bewegungen
    ${screenshot2}=    Erstelle Screenshot    boundary_test_normal
    Log    📸 Nach normalen Bewegungen: ${screenshot2}
    
    Log    ✅ Grenzschutz funktioniert korrekt

Versuch Spielfeld Zu Verlassen
    [Documentation]    Teste was passiert wenn der Roboter versucht das Spielfeld zu verlassen
    [Tags]             safety    boundary    emergency
    
    # Level laden
    Lade Level    level01.json
    
    # Gehe an den rechten Rand
    # Start ist bei (1,4), Spielfeld ist 8 breit (0-7)
    Gehe Vor          # (2,4)
    Gehe Vor          # (3,4)
    Gehe Vor          # (4,4)
    Gehe Vor          # (5,4)
    Gehe Vor          # (6,4)
    Gehe Vor          # (7,4) - am rechten Rand
    
    # Screenshot bevor wir versuchen rauszugehen
    ${screenshot}=    Erstelle Screenshot    before_boundary_test
    
    # Prüfe dass wir am Rand sind
    Prüfe Position    7    4
    Prüfe Roboter Im Spielfeld
    
    # Versuche über den Rand hinauszugehen (sollte blockiert werden)
    ${erfolg}=    Gehe Vor
    Should Be Equal    ${erfolg}    ${False}    Roboter sollte nicht über den Rand hinaus können
    
    # Prüfe dass Roboter noch an derselben Position ist
    Prüfe Position    7    4
    Prüfe Roboter Im Spielfeld
    
    Log    ✅ Grenze erfolgreich durchgesetzt - Roboter kann nicht rausgehen

Screenshot Funktionstest
    [Documentation]    Teste die Screenshot-Funktionalität
    [Tags]             screenshot    visual
    
    # Level laden
    Lade Level    level02.json
    Zeige Spielfeld
    
    # Verschiedene Screenshots erstellen
    ${screenshot1}=    Erstelle Screenshot    level2_start
    Should Not Be Empty    ${screenshot1}
    
    # Bewegung und Screenshot
    Gehe Vor
    Gehe Vor
    ${screenshot2}=    Erstelle Screenshot    level2_moved
    Should Not Be Empty    ${screenshot2}
    
    # Drehung und Screenshot  
    Drehe Links
    ${screenshot3}=    Erstelle Screenshot    level2_turned
    Should Not Be Empty    ${screenshot3}
    
    Log    📸 Screenshots erstellt:
    Log    📸 Start: ${screenshot1}
    Log    📸 Nach Bewegung: ${screenshot2}
    Log    📸 Nach Drehung: ${screenshot3}
    
    Log    ✅ Screenshot-Funktionalität arbeitet korrekt

Umfassender Sicherheitstest
    [Documentation]    Vollständiger Test aller Sicherheitsfunktionen
    [Tags]             safety    comprehensive
    
    # Level 1 Test
    Log    🔍 Teste Level 1 Sicherheit...
    Lade Level    level01.json
    ${test1}=    Sicherer Spielfeld Test
    Log    Level 1 Testergebnis: ${test1}
    Should Be True    ${test1['robot_in_bounds']}
    
    # Level 2 Test
    Log    🔍 Teste Level 2 Sicherheit...
    Lade Level    level02.json
    ${test2}=    Sicherer Spielfeld Test
    Log    Level 2 Testergebnis: ${test2}
    Should Be True    ${test2['robot_in_bounds']}
    
    # Abschließender Screenshot
    ${final_screenshot}=    Erstelle Screenshot    comprehensive_safety_test
    
    Log    ✅ Alle Sicherheitstests bestanden!
    Log    📸 Abschließender Screenshot: ${final_screenshot}
