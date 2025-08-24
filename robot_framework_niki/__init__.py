"""
Robot Framework Niki - Ein Programmierlernspiel

Dieses Paket implementiert ein Robot Framework-basiertes Lernspiel
nach dem Vorbild von "Niki der Roboter".
"""

__version__ = "1.0.0"
__author__ = "Robot Framework Niki Team"
__description__ = "Ein Programmierlernspiel basierend auf Robot Framework"

# Game Engine ist immer verfügbar
from .game_engine import RobotFrameworkGame

# Robot Framework Library nur importieren wenn verfügbar
try:
    from .RobotNikiLibrary import RobotNikiLibrary
    __all__ = ["RobotFrameworkGame", "RobotNikiLibrary"]
except ImportError:
    # Robot Framework nicht installiert - nur Game Engine verfügbar
    __all__ = ["RobotFrameworkGame"]
