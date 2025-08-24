"""
Einfache Robot Framework Library für das Niki-Spiel
"""

import sys
import os
from pathlib import Path

# Pfad zum Projekt hinzufügen
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from robot_framework_niki.game_engine import RobotFrameworkGame


class RobotNikiKeywords:
    """
    Robot Framework Keywords für das Niki-Spiel
    """
    
    ROBOT_LIBRARY_SCOPE = 'SUITE'
    
    def __init__(self):
        self.game = None
        self.level_loaded = False
    
    def lade_level(self, level_file):
        """Lädt ein Level aus einer JSON-Datei."""
        try:
            if not self.game:
                self.game = RobotFrameworkGame()
            
            level_path = Path(level_file)
            if not level_path.exists():
                # Versuche im levels-Verzeichnis
                level_path = Path("levels") / level_file
                if not level_path.exists():
                    level_path = Path("../levels") / level_file
            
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
    
    def gehe_vor(self):
        """Bewegt den Roboter ein Feld vorwärts."""
        self._check_game_initialized()
        
        success = self.game.move_robot_forward()
        if success:
            pos = self.game.robot.position
            print(f"🤖 Roboter bewegt sich zu Position ({pos.x}, {pos.y})")
        else:
            print(f"⚠️ Roboter kann nicht vorwärts gehen!")
        
        return success
    
    def drehe_links(self):
        """Dreht den Roboter um 90° nach links."""
        self._check_game_initialized()
        
        old_direction = self.game.robot.direction.name
        self.game.turn_robot_left()
        new_direction = self.game.robot.direction.name
        
        print(f"🔄 Roboter dreht sich von {old_direction} nach {new_direction}")
    
    def hebe_gegenstand_auf(self):
        """Sammelt einen Gegenstand vom aktuellen Feld."""
        self._check_game_initialized()
        
        success = self.game.pick_up_item()
        if success:
            items = len(self.game.robot.inventory)
            print(f"💎 Gegenstand aufgehoben! Inventar: {items} Gegenstände")
        else:
            print(f"⚠️ Kein Gegenstand zum Aufheben gefunden!")
        
        return success
    
    def prüfe_position(self, expected_x, expected_y):
        """Prüft ob sich der Roboter an der erwarteten Position befindet."""
        self._check_game_initialized()
        
        actual_x = self.game.robot.position.x
        actual_y = self.game.robot.position.y
        
        if actual_x != int(expected_x) or actual_y != int(expected_y):
            raise AssertionError(
                f"Roboter ist an Position ({actual_x}, {actual_y}), "
                f"erwartet war ({expected_x}, {expected_y})"
            )
        
        print(f"✅ Roboter ist korrekt an Position ({actual_x}, {actual_y})")
    
    def prüfe_richtung(self, expected_direction):
        """Prüft ob der Roboter in die erwartete Richtung blickt."""
        self._check_game_initialized()
        
        actual_direction = self.game.robot.direction.name
        expected_direction = str(expected_direction).upper()
        
        if actual_direction != expected_direction:
            raise AssertionError(
                f"Roboter blickt nach {actual_direction}, "
                f"erwartet war {expected_direction}"
            )
        
        print(f"✅ Roboter blickt korrekt nach {actual_direction}")
    
    def prüfe_inventar(self, expected_items):
        """Prüft die Anzahl der Gegenstände im Roboter-Inventar."""
        self._check_game_initialized()
        
        actual_items = len(self.game.robot.inventory)
        expected_items = int(expected_items)
        
        if actual_items != expected_items:
            raise AssertionError(
                f"Roboter hat {actual_items} Gegenstände im Inventar, "
                f"erwartet waren {expected_items}"
            )
        
        print(f"✅ Roboter hat korrekt {actual_items} Gegenstände im Inventar")
    
    def hole_spielzustand(self):
        """Gibt den aktuellen Spielzustand zurück."""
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


# Instanziierung für Robot Framework
RobotNikiKeywords = RobotNikiKeywords
