# class MazeDisplayer:
#     def __init__(self, maze: list[int]):
#         pass
# from mazegenerator import MazeGenerator

from models.gameSession import GameSession
import pygame

class GameDisplayer:
    def __init__(self, session: GameSession, window: pygame.Surface):
        self.screen = window
        self.session = session
        self.maze_window = self._draw_maze()


    def _draw_maze(self) -> pygame.Surface:
        maze = self.session.maze
        maze_h, maze_w = len(maze), len(maze[0])
        maze_window_size = (
            self.screen.get_width() * 0.8,
            self.screen.get_height() * 0.8
        )
        maze_window = pygame.Surface(maze_window_size)
        cell_w = maze_window_size[0] // maze_w
        cell_h = maze_window_size[1] // maze_h
        for i in range(maze_h):
            pos_w = 0
            pos_h = (i * cell_h) - 1 if i else 0
            for j in range(maze_w):
                up_left_corner = (pos_w, pos_h)
                up_right_corner = (pos_w + cell_w - 1, pos_h)
                down_left_corner = (pos_w, pos_h + cell_h - 1)
                down_right_corner = (pos_w + cell_w - 1, pos_h + cell_h - 1)
                if maze[i][j] & 1:
                    pygame.draw.line(maze_window, "red", up_left_corner, up_right_corner, 2)
                if maze[i][j] & 2:
                    pygame.draw.line(maze_window, "red", up_right_corner, down_right_corner, 2)
                if maze[i][j] & 4:
                    pygame.draw.line(maze_window, "red", down_left_corner, down_right_corner, 2)               
                if maze[i][j] & 8:
                    pygame.draw.line(maze_window, "red", up_left_corner, down_left_corner, 2)

                pos_w += cell_w

        return maze_window              


# maze_gen = MazeGenerator((70, 40), seed=337)

# maze = maze_gen.maze

# print(maze)