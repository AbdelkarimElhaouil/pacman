from typing import Any, TYPE_CHECKING
# from gameInitializer import GameInitializer


if TYPE_CHECKING:
    from .models.gameSession import GameSession

class GameEngine:
    def __init__(self, session: GameSession):
        self.session = session
        self.directions = {
            'r': (1, 0),
            'l': (-1, 0),
            'u': (0, -1),
            'd': (0, 1)
        }

    def __can_walk(self, direction: tuple[int, int]) -> bool:
        w, h = len(self.session.maze[0]), len(self.session.maze)
        pos_x, pos_y = self.session.player.position
        dir_x, dir_y = direction

        if not 0 <= pos_x + dir_x < w or 0 <= pos_y + dir_y < h:
            return False
        
        maze = self.session.maze
        if direction == (1, 0):
            return maze[pos_y][pos_x] & 2 == 0
        elif direction == (-1, 0):
            return maze[pos_y][pos_x] & 8 == 0
        elif direction == (0, 1):
            return maze[pos_y][pos_x] & 4 == 0
        elif direction == (0, -1):
            return maze[pos_y][pos_x] & 1 == 0
        else:
            return False


    def move_player(self, dest: str) -> None:
        if dest not in self.directions.keys():
            return
        direction = self.directions[dest]
        if not self.__can_walk(direction):
            return
        position = self.session.player.position
        new_position = (position[0] + direction[0], position[1] + direction[1])
        self.session.player.position = new_position
        # pacgums -> superpacgums
        # check if player is not eaten

    def move_ghosts(self) -> None:
        pass

    # def move_right(self) -> None:
    #     if not self.__can_walk((1, 0)):
    #         return
    #     x, y = self.session.player.position
    #     self.session.player.position = (x + 1, y)
    #     pass

    # def move_left(self) -> None:
    #     if not self.__can_walk((-1, 0)):
    #         return
    #     x, y = self.session.player.position
    #     self.session.player.position = (x - 1, y)        
    #     pass

    # def move_up(self) -> None:
    #     if not self.__can_walk((0, -1)):
    #         return
    #     x, y = self.session.player.position
    #     self.session.player.position = (x, y - 1)        
    #     pass

    # def move_down(self) -> None:
    #     if not self.__can_walk((0, 1)):
    #         return
    #     x, y = self.session.player.position
    #     self.session.player.position = (x, y + 1)
    #     pass

