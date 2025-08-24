"""
Robot Framework Niki - Ein Programmierlernspiel

Dieses Paket implementiert ein Robot Framework-basiertes Lernspiel
nach dem Vorbild von "Niki der Roboter".

Copyright (c) 2024 noordsestern

Licensed under the EUPL, Version 1.2 or – as soon they will be approved by the 
European Commission - subsequent versions of the EUPL (the "Licence");
You may not use this work except in compliance with the Licence.
You may obtain a copy of the Licence at:
https://joinup.ec.europa.eu/software/page/eupl
"""

__version__ = "1.0.0"
__author__ = "noordsestern"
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
