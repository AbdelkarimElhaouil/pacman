from .models.player import Player
from .models.ghost import Ghost
from .models.gameMap import GameMap
from mazegenerator import MazeGenerator
from typing import Any


class GameEngine:
    def __init__(self, map: GameMap):
        self.map = map
        pass