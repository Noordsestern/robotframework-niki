"""
Pygame-basierte Game Engine für Robot Framework Niki

Copyright (c) 2024 noordsestern

Licensed under the EUPL, Version 1.2 or – as soon they will be approved by the 
European Commission - subsequent versions of the EUPL (the "Licence");
You may not use this work except in compliance with the Licence.
You may obtain a copy of the Licence at:
https://joinup.ec.europa.eu/software/page/eupl
"""

import pygame
import json
import sys
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3


@dataclass
class Position:
    x: int
    y: int


@dataclass
class Robot:
    position: Position
    direction: Direction
    inventory: List[str]

    def __init__(self, x: int, y: int, direction: str = "NORTH"):
        self.position = Position(x, y)
        self.direction = Direction[direction]
        self.inventory = []


class GameObject:
    def __init__(self, x: int, y: int, obj_type: str, **kwargs):
        self.position = Position(x, y)
        self.type = obj_type
        self.properties = kwargs


class RobotFrameworkGame:
    """
    Hauptklasse für das Robot Framework Niki Spiel
    """
    
    def __init__(self, width: int = 800, height: int = 600):
        pygame.init()
        
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Robot Framework Niki")
        
        # Spiel-Zustand
        self.running = False
        self.clock = pygame.time.Clock()
        
        # Level-Daten
        self.level_data = None
        self.robot = None
        self.game_objects = []
        self.grid_size = 32
        self.level_width = 10
        self.level_height = 10
        
        # Farben (imbus-Design)
        self.colors = {
            'background': (243, 244, 246),  # Hell-grau
            'grid': (209, 213, 219),        # Grau
            'robot': (0, 124, 63),          # imbus-grün
            'wall': (31, 41, 55),           # Dunkel-grau
            'item': (245, 158, 11),         # Orange
            'target': (16, 185, 129),       # Erfolgs-grün
            'teleporter': (147, 51, 234)    # Lila
        }
        
        # Fonts
        pygame.font.init()
        self.font = pygame.font.Font(None, 24)
        
        # Assets-Pfad
        self.assets_path = Path(__file__).parent / "assets"
        
    def load_level(self, level_file: Path) -> bool:
        """
        Lädt ein Level aus einer JSON-Datei
        """
        try:
            if isinstance(level_file, str):
                level_file = Path(level_file)
                
            with open(level_file, 'r', encoding='utf-8') as f:
                self.level_data = json.load(f)
            
            # Level-Größe aus dem neuen Format setzen
            level_info = self.level_data['level']
            self.level_width = level_info['width']
            self.level_height = level_info['height']
            
            # Roboter initialisieren
            robot_start = level_info['robot_start']
            self.robot = Robot(
                robot_start['x'], 
                robot_start['y'], 
                robot_start['direction']
            )
            
            # Ziel setzen
            self.goal = Position(level_info['goal']['x'], level_info['goal']['y'])
            
            # Objekte laden (zuerst initialisieren)
            self.game_objects = []
            self.walls = []
            self.items = []
            self.obstacles = []
            
            # Ziel als erstes Objekt hinzufügen für Visualisierung
            goal_obj = GameObject(self.goal.x, self.goal.y, 'target')
            self.game_objects.append(goal_obj)
            
            # Wände laden
            for wall in level_info.get('walls', []):
                wall_obj = GameObject(wall['x'], wall['y'], 'wall')
                self.game_objects.append(wall_obj)
                self.walls.append(wall_obj.position)
            
            # Items laden
            for item in level_info.get('items', []):
                item_obj = GameObject(
                    item['x'], item['y'], 'item',
                    item_type=item['type']
                )
                self.game_objects.append(item_obj)
                self.items.append(item_obj)
            
            # Hindernisse laden
            for obstacle in level_info.get('obstacles', []):
                obstacle_obj = GameObject(
                    obstacle['x'], obstacle['y'], 'obstacle',
                    obstacle_type=obstacle.get('type', 'pushable')
                )
                self.game_objects.append(obstacle_obj)
                self.obstacles.append(obstacle_obj)
            
            print(f"Level geladen: {self.level_data['metadata']['name']}")
            print(f"Größe: {self.level_width}x{self.level_height}")
            print(f"Roboter startet bei ({self.robot.position.x}, {self.robot.position.y}) Richtung {self.robot.direction.name}")
            print(f"Ziel: ({self.goal.x}, {self.goal.y})")
            return True
            
        except Exception as e:
            print(f"Fehler beim Laden des Levels: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def move_robot_forward(self) -> bool:
        """
        Bewegt den Roboter ein Feld vorwärts mit erweiterten Sicherheitsprüfungen
        """
        if not self.robot:
            return False
        
        # Aktuelle Position für Debugging merken
        old_pos = Position(self.robot.position.x, self.robot.position.y)
        
        # Neue Position berechnen
        new_pos = Position(self.robot.position.x, self.robot.position.y)
        
        if self.robot.direction == Direction.NORTH:
            new_pos.y -= 1
        elif self.robot.direction == Direction.EAST:
            new_pos.x += 1
        elif self.robot.direction == Direction.SOUTH:
            new_pos.y += 1
        elif self.robot.direction == Direction.WEST:
            new_pos.x -= 1
        
        # ERSTE SICHERHEITSPRÜFUNG: Grenzen prüfen
        if (new_pos.x < 0 or new_pos.x >= self.level_width or 
            new_pos.y < 0 or new_pos.y >= self.level_height):
            print(f"🚫 Roboter kann nicht über den Spielfeldrand hinaus!")
            print(f"   Versuchte Position: ({new_pos.x}, {new_pos.y})")
            print(f"   Erlaubter Bereich: 0-{self.level_width-1} x 0-{self.level_height-1}")
            
            # NOTFALL-STOPP mit Screenshot
            self.emergency_stop(f"Versuch das Spielfeld zu verlassen: ({old_pos.x},{old_pos.y}) -> ({new_pos.x},{new_pos.y})")
            return False
        
        # Kollision mit Wänden prüfen
        for wall_pos in self.walls:
            if wall_pos.x == new_pos.x and wall_pos.y == new_pos.y:
                print("🧱 Roboter kann nicht durch Wände gehen!")
                return False
        
        # Bewegung ausführen
        self.robot.position = new_pos
        print(f"🤖 Roboter bewegt sich von ({old_pos.x}, {old_pos.y}) zu ({new_pos.x}, {new_pos.y})")
        
        # ZWEITE SICHERHEITSPRÜFUNG: Nach der Bewegung nochmals prüfen
        if not self.check_robot_bounds():
            print(f"🚨 KRITISCHER FEHLER: Roboter ist nach Bewegung außerhalb des Spielfelds!")
            self.emergency_stop(f"Roboter außerhalb nach Bewegung: ({new_pos.x}, {new_pos.y})")
            return False
        
        return True
    
    def turn_robot_left(self) -> None:
        """
        Dreht den Roboter um 90° nach links
        """
        if not self.robot:
            return
        
        direction_value = (self.robot.direction.value - 1) % 4
        self.robot.direction = Direction(direction_value)
        print(f"Roboter dreht sich nach links. Neue Richtung: {self.robot.direction.name}")
    
    def pick_up_item(self) -> bool:
        """
        Sammelt einen Gegenstand vom aktuellen Feld
        """
        if not self.robot:
            return False
        
        # Suche nach Items auf dem aktuellen Feld
        for item in self.items[:]:  # Kopie der Liste für sichere Iteration
            if (item.position.x == self.robot.position.x and 
                item.position.y == self.robot.position.y):
                
                item_type = item.properties.get('item_type', 'unbekannt')
                self.robot.inventory.append(item_type)
                self.items.remove(item)
                self.game_objects.remove(item)
                print(f"Roboter sammelt {item_type}")
                return True
        
        print("Kein Gegenstand zum Aufheben gefunden!")
        return False
    
    def drop_item(self) -> bool:
        """
        Legt einen Gegenstand ab
        """
        if not self.robot or not self.robot.inventory:
            print("Roboter hat nichts zum Ablegen!")
            return False
        
        # Ersten Gegenstand aus dem Inventar nehmen
        item_type = self.robot.inventory.pop(0)
        
        # Neues Item-Objekt erstellen
        new_item = GameObject(
            self.robot.position.x, self.robot.position.y, 
            'item', itemType=item_type
        )
        self.game_objects.append(new_item)
        
        print(f"Roboter legt {item_type} ab")
        return True
    
    def push_obstacle(self) -> bool:
        """
        Schiebt ein Hindernis in Bewegungsrichtung
        """
        if not self.robot:
            return False
        
        # Position vor dem Roboter berechnen
        front_pos = Position(self.robot.position.x, self.robot.position.y)
        
        if self.robot.direction == Direction.NORTH:
            front_pos.y -= 1
        elif self.robot.direction == Direction.EAST:
            front_pos.x += 1
        elif self.robot.direction == Direction.SOUTH:
            front_pos.y += 1
        elif self.robot.direction == Direction.WEST:
            front_pos.x -= 1
        
        # Suche nach schiebbaren Objekten
        for obj in self.game_objects:
            if (obj.position.x == front_pos.x and obj.position.y == front_pos.y 
                and obj.type in ['box', 'obstacle']):
                
                # Neue Position für das Objekt berechnen
                new_pos = Position(front_pos.x, front_pos.y)
                
                if self.robot.direction == Direction.NORTH:
                    new_pos.y -= 1
                elif self.robot.direction == Direction.EAST:
                    new_pos.x += 1
                elif self.robot.direction == Direction.SOUTH:
                    new_pos.y += 1
                elif self.robot.direction == Direction.WEST:
                    new_pos.x -= 1
                
                # Prüfen ob die neue Position frei ist
                if (new_pos.x >= 0 and new_pos.x < self.level_width and
                    new_pos.y >= 0 and new_pos.y < self.level_height):
                    
                    # Prüfen ob Zielposition frei ist
                    blocked = False
                    for other_obj in self.game_objects:
                        if (other_obj != obj and 
                            other_obj.position.x == new_pos.x and 
                            other_obj.position.y == new_pos.y and
                            other_obj.type in ['wall', 'box', 'obstacle']):
                            blocked = True
                            break
                    
                    if not blocked:
                        obj.position = new_pos
                        print(f"Hindernis geschoben zu ({new_pos.x}, {new_pos.y})")
                        return True
                
                print("Hindernis kann nicht geschoben werden!")
                return False
        
        print("Kein schiebbares Hindernis gefunden!")
        return False
    
    def pull_obstacle(self) -> bool:
        """
        Zieht ein Hindernis zur Roboter-Position
        """
        if not self.robot:
            return False
        
        # Position hinter dem Roboter berechnen
        behind_pos = Position(self.robot.position.x, self.robot.position.y)
        
        if self.robot.direction == Direction.NORTH:
            behind_pos.y += 1
        elif self.robot.direction == Direction.EAST:
            behind_pos.x -= 1
        elif self.robot.direction == Direction.SOUTH:
            behind_pos.y -= 1
        elif self.robot.direction == Direction.WEST:
            behind_pos.x += 1
        
        # Suche nach ziehbaren Objekten
        for obj in self.game_objects:
            if (obj.position.x == behind_pos.x and obj.position.y == behind_pos.y 
                and obj.type in ['box', 'obstacle']):
                
                # Objekt zur aktuellen Roboter-Position ziehen
                obj.position = Position(self.robot.position.x, self.robot.position.y)
                print(f"Hindernis gezogen zu ({obj.position.x}, {obj.position.y})")
                return True
        
        print("Kein ziehbares Hindernis gefunden!")
        return False
    
    def draw_grid(self):
        """
        Zeichnet das Spielfeld-Gitter
        """
        for x in range(self.level_width + 1):
            start_pos = (x * self.grid_size, 0)
            end_pos = (x * self.grid_size, self.level_height * self.grid_size)
            pygame.draw.line(self.screen, self.colors['grid'], start_pos, end_pos, 1)
        
        for y in range(self.level_height + 1):
            start_pos = (0, y * self.grid_size)
            end_pos = (self.level_width * self.grid_size, y * self.grid_size)
            pygame.draw.line(self.screen, self.colors['grid'], start_pos, end_pos, 1)
    
    def draw_pixel_sprite(self, x: int, y: int, color: Tuple[int, int, int], symbol: str = ""):
        """
        Zeichnet ein einfaches Pixel-Art Sprite
        """
        rect = pygame.Rect(x * self.grid_size + 2, y * self.grid_size + 2, 
                          self.grid_size - 4, self.grid_size - 4)
        pygame.draw.rect(self.screen, color, rect)
        
        # Schwarzer Rand für bessere Sichtbarkeit
        pygame.draw.rect(self.screen, (0, 0, 0), rect, 2)
        
        if symbol:
            # Größere Schrift für Symbole
            font = pygame.font.Font(None, self.grid_size - 8)
            text_surface = font.render(symbol, True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=rect.center)
            
            # Schatten für bessere Lesbarkeit
            shadow_surface = font.render(symbol, True, (0, 0, 0))
            shadow_rect = text_rect.copy()
            shadow_rect.x += 1
            shadow_rect.y += 1
            self.screen.blit(shadow_surface, shadow_rect)
            
            self.screen.blit(text_surface, text_rect)
    
    def draw_robot(self):
        """
        Zeichnet den Roboter mit Richtungsanzeige
        """
        if not self.robot:
            return
        
        # Roboter-Körper
        self.draw_pixel_sprite(
            self.robot.position.x, self.robot.position.y, 
            self.colors['robot']
        )
        
        # Richtungsanzeige
        center_x = self.robot.position.x * self.grid_size + self.grid_size // 2
        center_y = self.robot.position.y * self.grid_size + self.grid_size // 2
        
        # Pfeil für Richtung
        arrow_length = 10
        if self.robot.direction == Direction.NORTH:
            end_pos = (center_x, center_y - arrow_length)
        elif self.robot.direction == Direction.EAST:
            end_pos = (center_x + arrow_length, center_y)
        elif self.robot.direction == Direction.SOUTH:
            end_pos = (center_x, center_y + arrow_length)
        else:  # WEST
            end_pos = (center_x - arrow_length, center_y)
        
        pygame.draw.line(self.screen, (255, 255, 255), (center_x, center_y), end_pos, 3)
    
    def draw_objects(self):
        """
        Zeichnet alle Spielobjekte
        """
        for obj in self.game_objects:
            color = self.colors.get(obj.type, (128, 128, 128))
            symbol = ""
            
            if obj.type == 'wall':
                symbol = "■"  # Blockzeichen für Wände
                color = self.colors['wall']
            elif obj.type == 'item':
                symbol = "◆"  # Diamant für Items
                color = self.colors['item']
            elif obj.type == 'target':
                symbol = "★"  # Stern für Ziel
                color = self.colors['target']
            elif obj.type == 'teleporter':
                symbol = "◉"  # Kreis für Teleporter
                color = self.colors['teleporter']
            elif obj.type in ['box', 'obstacle']:
                symbol = "□"  # Box für Hindernisse
                color = (139, 69, 19)  # Braun
            
            self.draw_pixel_sprite(obj.position.x, obj.position.y, color, symbol)
    
    def draw_ui(self):
        """
        Zeichnet die Benutzeroberfläche
        """
        if not self.robot:
            return
        
        ui_x = self.level_width * self.grid_size + 20
        
        # Roboter-Info
        info_lines = [
            f"Position: ({self.robot.position.x}, {self.robot.position.y})",
            f"Richtung: {self.robot.direction.name}",
            f"Inventar: {len(self.robot.inventory)} Gegenstände"
        ]
        
        for i, line in enumerate(info_lines):
            text_surface = self.font.render(line, True, (0, 0, 0))
            self.screen.blit(text_surface, (ui_x, 20 + i * 25))
        
        # Inventar anzeigen
        if self.robot.inventory:
            inv_text = self.font.render("Inventar:", True, (0, 0, 0))
            self.screen.blit(inv_text, (ui_x, 120))
            
            for i, item in enumerate(self.robot.inventory):
                item_text = self.font.render(f"- {item}", True, (0, 0, 0))
                self.screen.blit(item_text, (ui_x, 145 + i * 20))
    
    def render(self):
        """
        Rendert das komplette Spiel
        """
        self.screen.fill(self.colors['background'])
        
        self.draw_grid()
        self.draw_objects()
        self.draw_robot()
        self.draw_ui()
        
        pygame.display.flip()
    
    def handle_events(self):
        """
        Behandelt Pygame-Events
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                # Debug-Steuerung
                if event.key == pygame.K_UP:
                    self.move_robot_forward()
                elif event.key == pygame.K_LEFT:
                    self.turn_robot_left()
                elif event.key == pygame.K_SPACE:
                    self.pick_up_item()
                elif event.key == pygame.K_d:
                    self.drop_item()
                elif event.key == pygame.K_p:
                    self.push_obstacle()
                elif event.key == pygame.K_l:
                    self.pull_obstacle()
    
    def run(self):
        """
        Hauptspiel-Schleife
        """
        self.running = True
        
        while self.running:
            self.handle_events()
            self.render()
            self.clock.tick(60)  # 60 FPS
        
        pygame.quit()
    
    def save_screenshot(self, prefix: str = "screenshot") -> str:
        """
        Speichert einen Screenshot des aktuellen Spielfelds
        
        Args:
            prefix: Präfix für den Dateinamen
            
        Returns:
            Pfad zur gespeicherten Datei
        """
        try:
            # Erstelle Screenshots-Ordner falls nicht vorhanden
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)
            
            # Zeitstempel für eindeutigen Dateinamen
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{prefix}_{timestamp}.png"
            filepath = screenshots_dir / filename
            
            # Screenshot speichern
            if self.screen:
                pygame.image.save(self.screen, str(filepath))
                print(f"📸 Screenshot gespeichert: {filepath}")
                return str(filepath)
            else:
                print("❌ Kein aktiver Bildschirm für Screenshot verfügbar")
                return ""
                
        except Exception as e:
            print(f"Fehler beim Speichern des Screenshots: {e}")
            return ""

    def get_game_state(self) -> Dict:
        """
        Gibt den aktuellen Spielzustand zurück
        """
        if not self.robot:
            return {}
        
        return {
            'robot_position': (self.robot.position.x, self.robot.position.y),
            'robot_direction': self.robot.direction.name,
            'inventory': self.robot.inventory.copy(),
            'objects': [(obj.position.x, obj.position.y, obj.type) for obj in self.game_objects]
        }


        
        print(f"Fehler beim Speichern des Screenshots: {e}")
        return False

    def check_robot_bounds(self) -> bool:
        """
        Überprüft ob der Roboter innerhalb der Spielfeldgrenzen ist
        """
        if not self.robot:
            return False
            
        return (0 <= self.robot.position.x < self.level_width and 
                0 <= self.robot.position.y < self.level_height)
    
    def emergency_stop(self, reason: str = "Spielfeld verlassen") -> str:
        """
        Stoppt das Spiel sofort und erstellt einen Screenshot
        
        Args:
            reason: Grund für den Stopp
            
        Returns:
            Pfad zum erstellten Screenshot
        """
        print(f"🚨 NOTFALL-STOPP: {reason}")
        
        # Screenshot erstellen
        screenshot_path = self.save_screenshot(prefix="emergency")
        
        # Roboter-Position protokollieren
        if self.robot:
            pos = self.robot.position
            print(f"🤖 Roboter-Position: ({pos.x}, {pos.y})")
            print(f"📏 Spielfeld-Größe: {self.level_width} x {self.level_height}")
            
            # Prüfen ob außerhalb der Grenzen
            if not self.check_robot_bounds():
                print(f"❌ Roboter ist außerhalb des Spielfelds!")
                print(f"   X: {pos.x} (erlaubt: 0-{self.level_width-1})")
                print(f"   Y: {pos.y} (erlaubt: 0-{self.level_height-1})")
        
        # Spiel stoppen
        self.running = False
        
        return screenshot_path

if __name__ == "__main__":
    # Test-Lauf
    game = RobotFrameworkGame()
    
    # Demo-Level erstellen
    demo_level = {
        "metadata": {
            "title": "Demo Level",
            "size": [10, 10]
        },
        "robot": {
            "startPosition": [1, 1],
            "direction": "NORTH"
        },
        "objects": [
            {"type": "wall", "x": 3, "y": 3},
            {"type": "wall", "x": 3, "y": 4},
            {"type": "item", "x": 5, "y": 2, "itemType": "diamond"},
            {"type": "target", "x": 8, "y": 8}
        ]
    }
    
    # Temporäres Level speichern
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(demo_level, f)
        temp_level_path = Path(f.name)
    
    if game.load_level(temp_level_path):
        print("Demo-Level geladen. Verwende Pfeiltasten zur Steuerung!")
        print("SPACE: Gegenstand aufheben, D: Ablegen, P: Schieben, L: Ziehen")
        game.run()
    
    # Aufräumen
    temp_level_path.unlink()
