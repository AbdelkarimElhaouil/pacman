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
        player = self.__createPlayer()
        ghosts = self.__createGhosts()
        w, h = self.configs["size"]
        maze = MazeGenerator(
            size=(w, h), perfect=False,
            seed=self.configs["seed"]
        )
        pacgums = [[True] * w for _ in range(h)]
        # self.map = 
        return GameMap(maze, player, ghosts, pacgums)


    def __createPlayer(self) -> Player:
        

    def __createGhosts(self) -> list[Ghost]:
        pass