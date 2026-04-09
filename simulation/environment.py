import pygame
from config import *

pygame.init()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

def draw_grid():
    gap = WIDTH // ROWS
    for i in range(ROWS):
        pygame.draw.line(WIN, GREY, (0, i*gap), (WIDTH, i*gap))
        pygame.draw.line(WIN, GREY, (i*gap, 0), (i*gap, HEIGHT))

def draw(win, path):
    win.fill(WHITE)
    gap = WIDTH // ROWS

    for node in path:
        pygame.draw.rect(win, BLUE, (node[0]*gap, node[1]*gap, gap, gap))

    draw_grid()
    pygame.display.update()