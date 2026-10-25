from mazegenerator import MazeGenerator
import pygame
import random

maze = MazeGenerator((45, 50), seed=10).maze

# print(maze)

pygame.init()
screen = pygame.display.set_mode((1080, 720), flags=pygame.RESIZABLE)
screen.fill("black")
pygame.display.set_caption("MAZE")
clock = pygame.time.Clock()


rows = len(maze)
cols = len(maze[0])


def draw_maze(grid: list[list[int]], window: pygame.Surface) -> None:
    cell_w = window.get_width() // cols
    cell_h = window.get_height() // rows
    line_width = 7
    window.fill("black")

    x = y = 0
    for i in range(rows):
        cell = pygame.Surface((cell_w, cell_h))
        for j in range(cols):
            # cell.fill("black")
            # if grid[i][j] & 1:
            #     pygame.draw.line(cell, "darkblue", (0, 0), (cell_w, 0), 10)
            # if grid[i][j] & 2:
            #     pygame.draw.line(cell, "darkblue", ( cell_w, 0), (cell_w,  cell_h), 10)
            # if grid[i][j] & 4:
            #     pygame.draw.line(cell, "darkblue", (0, cell_h), (cell_w,  cell_h), 10)
            # if grid[i][j] & 8:
            #     pygame.draw.line(cell, "darkblue", (0, 0), (0, cell_h), 10)

            if grid[i][j] & 1:
                pygame.draw.line(screen, "darkblue", (x, y), (x + cell_w, y), line_width)
            if grid[i][j] & 2:
                pygame.draw.line(screen, "darkblue", (x + cell_w, y), (x + cell_w, y + cell_h), line_width)
            if grid[i][j] & 4:
                pygame.draw.line(screen, "darkblue", (x, y + cell_h), (x + cell_w,  y + cell_h), line_width)
            if grid[i][j] & 8:
                pygame.draw.line(screen, "darkblue", (x, y), (x, y + cell_h), line_width)

            screen.blit(cell, (x, y))
            x += cell_w

        y += cell_h
        x = 0


def draw_circle(dest: tuple[int, int], window: pygame.Surface) -> None:
    # pos_x, pos_y = pos
    # dir_x, dir_y = dir
    cell_w = window.get_width() // cols
    cell_h = window.get_height() // rows
    radius = 2
    pos_x = (cell_w // 2) - radius
    pos_y = (cell_h // 2) - radius
    pygame.draw.circle(window, "red", (pos_x, pos_y), radius)


running = True
draw_maze(maze, screen)

x = y = 0

while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
            break

        if e.type == pygame.VIDEORESIZE:
            # w, h = screen.get_width(), screen.get_height()
            # screen = pygame.display.set_mode((w, h), pygame.RESIZABLE)
            draw_maze(maze, screen)

    draw_circle((0, 0), screen)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
    