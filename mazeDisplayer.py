from mazegenerator import MazeGenerator
import pygame
import random

maze = MazeGenerator((15, 15), seed=99).maze

# height = 1080 // 15
# width = 720 // 15

# print(maze)

pygame.init()
screen = pygame.display.set_mode((1020, 1020), flags=pygame.RESIZABLE)
# ghost = pygame.image.load("res/characters/red-ghost.png")
# ghost = pygame.transform.scale(ghost, (5,5))
# pygame.display.set_caption("MAZE")
# pygame.display.set_icon(ghost)
# screen.fill("red")
clock = pygame.time.Clock()


rows = len(maze)
cols = len(maze[0])


def draw_maze(grid: list[list[int]], window: pygame.Surface) -> None:
    cell_w = window.get_width() // cols
    cell_h = window.get_height() // rows
    line_width = 3
    # window.fill("red")
    screen.fill("black")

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

            # screen.blit(cell, (x, y))
            x += cell_w

        y += cell_h
        x = 0


def move_circle(src: tuple[int, int], dest: tuple[int, int], window: pygame.Surface) -> tuple[int, int]:
    radius = 2
    cell_w = window.get_width() // cols
    cell_h = window.get_height() // rows
    if not 0 <= src[0] + dest[0] < cols or not 0 <= src[1] + dest[1] < rows:
        pos_x = src[0] * cell_w + (cell_w // 2) - radius
        pos_y = src[1] * cell_h + (cell_h // 2) - radius
        pygame.draw.circle(window, "red", (pos_x, pos_y), radius)
        return src
    # else:
    pos_x, pos_y = src
    if dest == (1, 0) and maze[pos_y][pos_x] & 2 != 0:
        new_x, new_y = src
    elif dest == (-1, 0) and maze[pos_y][pos_x] & 8 != 0:
        new_x, new_y = src
    elif dest == (0, 1) and  maze[pos_y][pos_x] & 4 != 0:
        new_x, new_y = src
    elif dest == (0, -1) and maze[pos_y][pos_x] & 1 != 0:
        new_x, new_y = src
    else:
        new_x, new_y = src[0] + dest[0], src[1] + dest[1]


    pos_x = new_x * cell_w + (cell_w // 2) - radius
    pos_y = new_y * cell_h + (cell_h // 2) - radius



    
    pygame.draw.circle(window, "red", (pos_x, pos_y), radius)
    return (new_x, new_y)


running = True
# screen.fill("blue")
draw_maze(maze, screen)
move_circle((rows//2, cols//2), (0, 0), screen)

x = y = 0

while running:
    # screen.fill('red')
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
            break

        if e.type == pygame.VIDEORESIZE:
            draw_maze(maze, screen)

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_LEFT:
                draw_maze(maze, screen)
                x, y = move_circle((x, y), (-1, 0), screen)
            elif e.key == pygame.K_RIGHT:
                draw_maze(maze, screen)
                x, y = move_circle((x, y), (1, 0), screen)
            elif e.key == pygame.K_UP:
                draw_maze(maze, screen)
                x, y = move_circle((x, y), (0, -1), screen)
            elif e.key == pygame.K_DOWN:
                draw_maze(maze, screen)
                x, y = move_circle((x, y), (0, 1), screen)


    pygame.display.update()
    clock.tick(60)

pygame.quit()
