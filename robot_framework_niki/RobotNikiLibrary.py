"""
Robot Framework Library für das Niki-Spiel

Copyright (c) 2024 noordsestern

Licensed under the EUPL, Version 1.2 or – as soon they will be approved by the 
European Commission - subsequent versions of the EUPL (the "Licence");
You may not use this work except in compliance with the Licence.
You may obtain a copy of the Licence at:
https://joinup.ec.europa.eu/software/page/eupl
"""

from pathlib import Path
from typing import Optional, Dict
from robot.api.deco import keyword, library
import pygame

# Absolute Imports für Robot Framework
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from robot_framework_niki.game_engine import RobotFrameworkGame


@library(scope='TEST SUITE', auto_keywords=True)
class RobotNikiLibrary:
    """
    Robot Framework Library für das Niki-Spiel
    
    Diese Library stellt Keywords zur Verfügung, um das Robot Framework Niki-Spiel
    zu steuern. Die Keywords entsprechen den Aktionen, die der Roboter im Spiel
    ausführen kann.
    
    = Verfügbare Keywords =
    - `Gehe Vor`: Bewegt den Roboter ein Feld vorwärts
    - `Drehe Links`: Dreht den Roboter um 90° nach links  
    - `Hebe Gegenstand Auf`: Sammelt einen Gegenstand vom aktuellen Feld
    - `Lege Gegenstand Ab`: Legt einen Gegenstand ab
    - `Schiebe Hindernis`: Schiebt ein Hindernis in Bewegungsrichtung
    - `Ziehe Hindernis`: Zieht ein Hindernis zur Roboter-Position
    
    = Beispiel =
    | *** Settings ***
    | Library    RobotNikiLibrary
    |
    | *** Test Cases ***
    | Löse Level 1
    |     Lade Level    level01.json
    |     Gehe Vor
    |     Drehe Links
    |     Gehe Vor
    |     Hebe Gegenstand Auf
    """
    
    ROBOT_LIBRARY_SCOPE = 'TEST SUITE'
    ROBOT_LIBRARY_VERSION = '1.0.0'
    
    def __init__(self):
        """Initialisiert die Robot Framework Library"""
        self.game: Optional[RobotFrameworkGame] = None
        self.level_loaded = False
        self.auto_display = False  # Automatische Visualisierung standardmäßig aus
    
    @keyword('Lade Level')
    def load_level(self, level_file: str) -> bool:
        """
        Lädt ein Level aus einer JSON-Datei.
        
        Args:
            level_file: Pfad zur Level-Datei (JSON-Format)
            
        Returns:
            True wenn das Level erfolgreich geladen wurde
            
        Example:
            | Lade Level    levels/level01.json |
        """
        try:
            if not self.game:
                self.game = RobotFrameworkGame()
            
            level_path = Path(level_file)
            if not level_path.exists():
                # Versuche im levels-Verzeichnis
                level_path = Path("levels") / level_file
                if not level_path.exists():
                    level_path = Path("../levels") / level_file
                    if not level_path.exists():
                        raise FileNotFoundError(f"Level-Datei nicht gefunden: {level_file}")
            
            success = self.game.load_level(level_path)
            self.level_loaded = success
            
            if success:
                print(f"✅ Level erfolgreich geladen: {level_file}")
            else:
                print(f"❌ Fehler beim Laden des Levels: {level_file}")
            
            return success
            
        except Exception as e:
            print(f"❌ Fehler beim Laden des Levels: {e}")
            return False
    
    @keyword('Gehe Vor')
    def move_forward(self) -> bool:
        """
        Bewegt den Roboter ein Feld in die aktuelle Blickrichtung.
        
        Returns:
            True wenn die Bewegung erfolgreich war
            
        Raises:
            RuntimeError: Wenn kein Level geladen ist oder Roboter das Spielfeld verlässt
            
        Example:
            | Gehe Vor |
        """
        self._check_game_initialized()
        
        # Sicherheitsprüfung vor der Bewegung
        if not self.game.check_robot_bounds():
            screenshot_path = self.game.emergency_stop("Roboter bereits außerhalb des Spielfelds")
            raise RuntimeError(f"🚨 KRITISCHER FEHLER: Roboter ist außerhalb des Spielfelds! Screenshot: {screenshot_path}")
        
        success = self.game.move_robot_forward()
        if success:
            pos = self.game.robot.position
            print(f"🤖 Roboter bewegt sich zu Position ({pos.x}, {pos.y})")
            
            # Nochmalige Sicherheitsprüfung nach der Bewegung
            if not self.game.check_robot_bounds():
                screenshot_path = self.game.emergency_stop("Roboter nach Bewegung außerhalb")
                raise RuntimeError(f"🚨 NOTFALL: Roboter hat das Spielfeld verlassen! Screenshot: {screenshot_path}")
        else:
            print(f"⚠️ Roboter kann nicht vorwärts gehen!")
        
        # Automatisches Update der Visualisierung
        if self.auto_display:
            self._update_display()
        
        return success
    
    @keyword('Drehe Links')
    def turn_left(self):
        """
        Dreht den Roboter um 90° nach links (gegen den Uhrzeigersinn).
        
        Example:
            | Drehe Links |
        """
        self._check_game_initialized()
        
        old_direction = self.game.robot.direction.name
        self.game.turn_robot_left()
        new_direction = self.game.robot.direction.name
        
        print(f"🔄 Roboter dreht sich von {old_direction} nach {new_direction}")
        
        # Automatisches Update der Visualisierung
        if self.auto_display:
            self._update_display()
    
    @keyword('Hebe Gegenstand Auf')
    def pick_up_item(self) -> bool:
        """
        Sammelt einen Gegenstand vom aktuellen Feld.
        
        Returns:
            True wenn ein Gegenstand aufgehoben wurde
            
        Example:
            | Hebe Gegenstand Auf |
        """
        self._check_game_initialized()
        
        success = self.game.pick_up_item()
        if success:
            items = len(self.game.robot.inventory)
            print(f"💎 Gegenstand aufgehoben! Inventar: {items} Gegenstände")
        else:
            print(f"⚠️ Kein Gegenstand zum Aufheben gefunden!")
        
        # Automatisches Update der Visualisierung
        if self.auto_display:
            self._update_display()
        
        return success
    
    @keyword('Lege Gegenstand Ab')
    def drop_item(self) -> bool:
        """
        Legt einen Gegenstand aus dem Inventar auf dem aktuellen Feld ab.
        
        Returns:
            True wenn ein Gegenstand abgelegt wurde
            
        Example:
            | Lege Gegenstand Ab |
        """
        self._check_game_initialized()
        
        success = self.game.drop_item()
        if success:
            items = len(self.game.robot.inventory)
            print(f"📤 Gegenstand abgelegt! Inventar: {items} Gegenstände")
        else:
            print(f"⚠️ Kein Gegenstand zum Ablegen im Inventar!")
        
        return success
    
    @keyword('Schiebe Hindernis')
    def push_obstacle(self) -> bool:
        """
        Schiebt ein Hindernis in die aktuelle Blickrichtung des Roboters.
        
        Returns:
            True wenn ein Hindernis geschoben wurde
            
        Example:
            | Schiebe Hindernis |
        """
        self._check_game_initialized()
        
        success = self.game.push_obstacle()
        if success:
            print(f"📦 Hindernis erfolgreich geschoben!")
        else:
            print(f"⚠️ Kein schiebbares Hindernis gefunden oder Weg blockiert!")
        
        return success
    
    @keyword('Ziehe Hindernis')
    def pull_obstacle(self) -> bool:
        """
        Zieht ein Hindernis zur aktuellen Position des Roboters.
        
        Returns:
            True wenn ein Hindernis gezogen wurde
            
        Example:
            | Ziehe Hindernis |
        """
        self._check_game_initialized()
        
        success = self.game.pull_obstacle()
        if success:
            print(f"🔗 Hindernis erfolgreich gezogen!")
        else:
            print(f"⚠️ Kein ziehbares Hindernis gefunden!")
        
        return success
    
    @keyword('Zeige Spielfeld')
    def show_game(self):
        """
        Öffnet das Spielfeld-Fenster zur visuellen Darstellung.
        
        Example:
            | Zeige Spielfeld |
        """
        self._check_game_initialized()
        
        print("🎮 Zeige aktuelles Spielfeld...")
        
        # Spiel rendern und für 2 Sekunden anzeigen
        self.game.screen.fill(self.game.colors['background'])
        self.game.draw_grid()
        self.game.draw_objects() 
        self.game.draw_robot()
        self.game.draw_ui()
        
        # Zusätzliche Info am Bildschirm
        font = pygame.font.Font(None, 24)
        info_text = f"Level: {self.game.level_data['metadata']['name']}"
        text_surface = font.render(info_text, True, (0, 0, 0))
        self.game.screen.blit(text_surface, (10, 10))
        
        pygame.display.flip()
        
        # Kurz anzeigen, dann automatisch schließen
        import time
        print("✅ Spielfeld wird für 2 Sekunden angezeigt...")
        time.sleep(2)
        
        print("✅ Spielfeld-Anzeige beendet.")

    @keyword('Aktiviere Live Visualisierung')
    def enable_auto_display(self):
        """
        Aktiviert die automatische Visualisierung nach jeder Aktion.
        
        Example:
            | Aktiviere Live Visualisierung |
        """
        self.auto_display = True
        print("🎮 Live-Visualisierung aktiviert! Das Spielfeld wird nach jeder Aktion aktualisiert.")

    @keyword('Deaktiviere Live Visualisierung') 
    def disable_auto_display(self):
        """
        Deaktiviert die automatische Visualisierung.
        
        Example:
            | Deaktiviere Live Visualisierung |
        """
        self.auto_display = False
        print("⏸️ Live-Visualisierung deaktiviert.")

    @keyword('Aktualisiere Spielfeld')
    def update_display(self):
        """
        Aktualisiert das Spielfeld manuell.
        
        Example:
            | Aktualisiere Spielfeld |
        """
        self._check_game_initialized()
        self._update_display()
        print("🔄 Spielfeld manuell aktualisiert.")

    @keyword('Starte Interaktives Spiel')
    def start_interactive_game(self):
        """
        Startet das interaktive Spiel-Fenster mit Tastatursteuerung.
        
        Example:
            | Starte Interaktives Spiel |
        """
        self._check_game_initialized()
        
        print("🎮 Starte interaktives Spielfeld-Fenster...")
        print("💡 Steuerung: ↑=Vorwärts, ←=Links drehen, SPACE=Aufheben, ESC=Schließen")
        
        # Interaktives Spiel-Fenster
        running = True
        clock = pygame.time.Clock()
        
        while running:
            # Events behandeln
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_UP:
                        success = self.game.move_robot_forward()
                        print(f"Vorwärts: {'✅' if success else '❌'}")
                    elif event.key == pygame.K_LEFT:
                        self.game.turn_robot_left()
                        print(f"🔄 Links gedreht zu {self.game.robot.direction.name}")
                    elif event.key == pygame.K_SPACE:
                        success = self.game.pick_up_item()
                        if success:
                            print(f"💎 Item aufgehoben! Inventar: {len(self.game.robot.inventory)}")
            
            # Spiel rendern
            self.game.screen.fill(self.game.colors['background'])
            self.game.draw_grid()
            self.game.draw_objects()
            self.game.draw_robot()
            self.game.draw_ui()
            
            # Steuerungshinweise
            font = pygame.font.Font(None, 20)
            controls = [
                "Steuerung:",
                "↑ = Vorwärts",
                "← = Links drehen", 
                "SPACE = Aufheben",
                "ESC = Schließen"
            ]
            ui_x = self.game.level_width * self.game.grid_size + 20
            for i, text in enumerate(controls):
                color = (0, 0, 0) if i == 0 else (100, 100, 100)
                text_surface = font.render(text, True, color)
                self.game.screen.blit(text_surface, (ui_x, 200 + i * 22))
            
            pygame.display.flip()
            clock.tick(60)
        
        print("✅ Interaktives Spiel beendet.")
    
    @keyword('Prüfe Position')
    def check_position(self, expected_x: int, expected_y: int):
        """
        Prüft ob sich der Roboter an der erwarteten Position befindet.
        
        Args:
            expected_x: Erwartete X-Koordinate
            expected_y: Erwartete Y-Koordinate
            
        Raises:
            AssertionError: Wenn die Position nicht stimmt
            
        Example:
            | Prüfe Position    5    3 |
        """
        self._check_game_initialized()
        
        actual_x = self.game.robot.position.x
        actual_y = self.game.robot.position.y
        
        if actual_x != expected_x or actual_y != expected_y:
            raise AssertionError(
                f"Roboter ist an Position ({actual_x}, {actual_y}), "
                f"erwartet war ({expected_x}, {expected_y})"
            )
        
        print(f"✅ Roboter ist korrekt an Position ({actual_x}, {actual_y})")
    
    @keyword('Prüfe Richtung')
    def check_direction(self, expected_direction: str):
        """
        Prüft ob der Roboter in die erwartete Richtung blickt.
        
        Args:
            expected_direction: Erwartete Richtung (NORTH, EAST, SOUTH, WEST)
            
        Raises:
            AssertionError: Wenn die Richtung nicht stimmt
            
        Example:
            | Prüfe Richtung    NORTH |
        """
        self._check_game_initialized()
        
        actual_direction = self.game.robot.direction.name
        expected_direction = expected_direction.upper()
        
        if actual_direction != expected_direction:
            raise AssertionError(
                f"Roboter blickt nach {actual_direction}, "
                f"erwartet war {expected_direction}"
            )
        
        print(f"✅ Roboter blickt korrekt nach {actual_direction}")
    
    @keyword('Prüfe Inventar')
    def check_inventory(self, expected_items: int):
        """
        Prüft die Anzahl der Gegenstände im Roboter-Inventar.
        
        Args:
            expected_items: Erwartete Anzahl von Gegenständen
            
        Raises:
            AssertionError: Wenn die Anzahl nicht stimmt
            
        Example:
            | Prüfe Inventar    3 |
        """
        self._check_game_initialized()
        
        actual_items = len(self.game.robot.inventory)
        
        if actual_items != expected_items:
            raise AssertionError(
                f"Roboter hat {actual_items} Gegenstände im Inventar, "
                f"erwartet waren {expected_items}"
            )
        
        print(f"✅ Roboter hat korrekt {actual_items} Gegenstände im Inventar")
    
    @keyword('Prüfe Ziel Erreicht')
    def check_goal_reached(self):
        """
        Prüft ob der Roboter das Ziel erreicht hat.
        
        Raises:
            AssertionError: Wenn das Ziel nicht erreicht wurde
            
        Example:
            | Prüfe Ziel Erreicht |
        """
        self._check_game_initialized()
        
        robot_x = self.game.robot.position.x
        robot_y = self.game.robot.position.y
        goal_x = self.game.goal.x
        goal_y = self.game.goal.y
        
        if robot_x != goal_x or robot_y != goal_y:
            raise AssertionError(
                f"Roboter ist an Position ({robot_x}, {robot_y}), "
                f"aber das Ziel ist bei ({goal_x}, {goal_y})"
            )
        
        print(f"🎯 ✅ Ziel erreicht! Roboter ist am Ziel bei ({robot_x}, {robot_y})")
    
    @keyword('Ist Ziel Erreicht')
    def is_goal_reached(self) -> bool:
        """
        Prüft ob der Roboter das Ziel erreicht hat (ohne Fehler zu werfen).
        
        Returns:
            True wenn das Ziel erreicht wurde
            
        Example:
            | ${erreicht}=    Ist Ziel Erreicht |
        """
        self._check_game_initialized()
        
        robot_x = self.game.robot.position.x
        robot_y = self.game.robot.position.y
        goal_x = self.game.goal.x
        goal_y = self.game.goal.y
        
        reached = (robot_x == goal_x and robot_y == goal_y)
        
        if reached:
            print(f"🎯 ✅ Ziel erreicht! Roboter ist am Ziel bei ({robot_x}, {robot_y})")
        else:
            print(f"🎯 ⏳ Ziel noch nicht erreicht. Roboter bei ({robot_x}, {robot_y}), Ziel bei ({goal_x}, {goal_y})")
        
        return reached
    
    @keyword('Hole Spielzustand')
    def get_game_state(self) -> dict:
        """
        Gibt den aktuellen Spielzustand zurück.
        
        Returns:
            Dictionary mit Roboter-Position, Richtung, Inventar und Objekten
            
        Example:
            | ${state}=    Hole Spielzustand |
            | Log    ${state} |
        """
        self._check_game_initialized()
        
        state = self.game.get_game_state()
        print(f"📊 Aktueller Spielzustand: {state}")
        return state
    
    def _check_game_initialized(self):
        """Prüft ob das Spiel initialisiert wurde"""
        if not self.game or not self.level_loaded:
            raise RuntimeError(
                "Kein Level geladen! Verwende zuerst das Keyword 'Lade Level'."
            )
    
    def _update_display(self, delay: float = 0.5):
        """
        Aktualisiert die Spielfeld-Anzeige nach Aktionen
        
        Args:
            delay: Wartezeit in Sekunden für bessere Sichtbarkeit
        """
        if self.game and self.level_loaded:
            try:
                # Bildschirm neu zeichnen
                self.game.screen.fill(self.game.colors['background'])
                self.game.draw_grid()
                self.game.draw_objects()
                self.game.draw_robot()
                self.game.draw_ui()
                
                # Level-Info anzeigen
                font = pygame.font.Font(None, 24)
                info_text = f"Level: {self.game.level_data['metadata']['name']}"
                text_surface = font.render(info_text, True, (0, 0, 0))
                self.game.screen.blit(text_surface, (10, 10))
                
                # Live-Status anzeigen
                status_text = "🔴 LIVE" if self.auto_display else ""
                if status_text:
                    status_surface = font.render(status_text, True, (255, 0, 0))
                    self.game.screen.blit(status_surface, (10, 35))
                
                pygame.display.flip()
                
                # Kurze Pause für bessere Sichtbarkeit
                import time
                time.sleep(delay)
                
            except Exception as e:
                print(f"Warnung: Visualisierung konnte nicht aktualisiert werden: {e}")

    @keyword('Erstelle Screenshot')
    def take_screenshot(self, filename: str = "") -> str:
        """
        Erstellt einen Screenshot des aktuellen Spielfelds.
        
        Args:
            filename: Optionaler Dateiname (ohne Endung)
            
        Returns:
            Pfad zur Screenshot-Datei
            
        Example:
            | ${pfad} = | Erstelle Screenshot |
            | ${pfad} = | Erstelle Screenshot | test_situation |
        """
        self._check_game_initialized()
        
        prefix = filename if filename else "manual_screenshot"
        screenshot_path = self.game.save_screenshot(prefix)
        
        if screenshot_path:
            print(f"📸 Screenshot erstellt: {screenshot_path}")
        else:
            print(f"❌ Screenshot konnte nicht erstellt werden")
            
        return screenshot_path

    @keyword('Prüfe Roboter Im Spielfeld')
    def check_robot_in_bounds(self) -> bool:
        """
        Überprüft ob der Roboter innerhalb der Spielfeldgrenzen ist.
        
        Returns:
            True wenn Roboter im Spielfeld ist
            
        Raises:
            RuntimeError: Wenn Roboter außerhalb des Spielfelds ist
            
        Example:
            | Prüfe Roboter Im Spielfeld |
        """
        self._check_game_initialized()
        
        if self.game.check_robot_bounds():
            pos = self.game.robot.position
            print(f"✅ Roboter ist im Spielfeld: ({pos.x}, {pos.y})")
            return True
        else:
            pos = self.game.robot.position
            screenshot_path = self.game.emergency_stop("Roboter-Grenzprüfung fehlgeschlagen")
            raise RuntimeError(f"🚨 Roboter ist außerhalb des Spielfelds: ({pos.x}, {pos.y}) Screenshot: {screenshot_path}")

    @keyword('Sicherer Spielfeld Test')
    def safe_field_test(self) -> Dict:
        """
        Führt einen umfassenden Test der Spielfeld-Sicherheit durch.
        
        Returns:
            Dictionary mit Testergebnissen
            
        Example:
            | ${ergebnis} = | Sicherer Spielfeld Test |
        """
        self._check_game_initialized()
        
        results = {
            'robot_in_bounds': False,
            'field_size': f"{self.game.level_width}x{self.game.level_height}",
            'robot_position': '',
            'screenshot_path': ''
        }
        
        try:
            # Roboter-Position erfassen
            if self.game.robot:
                pos = self.game.robot.position
                results['robot_position'] = f"({pos.x}, {pos.y})"
                
                # Grenzen prüfen
                if self.game.check_robot_bounds():
                    results['robot_in_bounds'] = True
                    print(f"✅ Sicherheitstest bestanden: Roboter bei {results['robot_position']}")
                else:
                    print(f"❌ Sicherheitstest fehlgeschlagen: Roboter außerhalb bei {results['robot_position']}")
                    results['screenshot_path'] = self.game.save_screenshot("safety_test_failed")
            
        except Exception as e:
            print(f"❌ Fehler beim Sicherheitstest: {e}")
            results['screenshot_path'] = self.game.save_screenshot("safety_test_error")
        
        return results


# Alias für einfachere Verwendung
RobotFrameworkNiki = RobotNikiLibrary
