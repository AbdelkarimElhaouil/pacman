
from typing import TYPE_CHECKING
from enum import Enum
import time

if TYPE_CHECKING:
    from .player import Player
    from .ghost import Ghost


class SessionState(Enum):
    OVER = 0
    RUNNING = 1
    PAUSED = 2



class GameSession:
    def __init__(
            self, maze: list[list[int]], player: Player,
            ghosts: list[Ghost], pacgums: list[list[int]]
    ):
        self.maze = maze
        self.start_time = time.time()
        self.ghosts = ghosts
        self.player = player
        self.pacgums = pacgums
        self.state = SessionState(2)


# GameSession([], None, [], [])