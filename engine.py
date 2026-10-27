from typing import Any, TYPE_CHECKING
# from gameInitializer import GameInitializer


if TYPE_CHECKING:
    from .models.gameMap import GameMap

class GameEngine:
    def __init__(self, map: GameMap):
        self.map = map
        # self.

