
from typing import TYPE_CHECKING

if TYPE_CHECKING:    
    from .player import Player
    from .ghost import Ghost


class GameSession:
    def __init__(
            self, maze: list[list[int]], player: Player,
            ghosts: list[Ghost], pacgums: list[list[int]]
    ):
        self.maze = maze
        self.ghosts = ghosts
        self.player = player
        self.pacgums = pacgums