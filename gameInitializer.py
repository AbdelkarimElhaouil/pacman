from .models.player import Player
from .models.ghost import Ghost
from .models.gameMap import GameMap
from mazegenerator import MazeGenerator
from typing import Any


class GameInitializer:
    def __init__(self, gameConfigs: dict[str, Any]):
        self.configs = gameConfigs
        gameMap = self.initGame()
        pass

    def initGame(self) -> GameMap:
        w, h = self.configs["size"]
        self._maze = MazeGenerator(
            size=(w, h), perfect=False,
            seed=self.configs["seed"]
        )
        self._player = self.__createPlayer()
        self._ghosts = self.__createGhosts()
        self._pacgums = [[True] * w for _ in range(h)]
        # self.map = 
        return GameMap(self._maze, self._player, self._ghosts, self._pacgums)


    def __createPlayer(self) -> Player:
        w, h = len(self._maze[0]), len(self._maze)
        pos_y = h // 2
        pos_x = w // 2 if not w % 2 else w // 2 - 1
        return Player(
            (pos_x, pos_y), 3, 0
        )
  

    def __createGhosts(self) -> list[Ghost]:
        w, h = len(self._maze[0]), len(self._maze)
        positions = [
            (0, 1), (0, h - 2),
            (w - 1, 1), (w - 1, h - 2) 
        ]
        ghosts = []
        for pos, i in enumerate(positions, 1):
            ghosts.append(Ghost(i, pos))

        return ghosts
        