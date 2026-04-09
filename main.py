import pygame
from simulation.environment import *
from src.path_planning.astar import astar

def create_grid():
    grid = {}
    for i in range(30):
        for j in range(30):
            neighbors = []
            if i > 0: neighbors.append((i-1, j))
            if i < 29: neighbors.append((i+1, j))
            if j > 0: neighbors.append((i, j-1))
            if j < 29: neighbors.append((i, j+1))
            grid[(i,j)] = neighbors
    return grid

def main():
    grid = create_grid()
    start = (0, 0)
    end = (25, 25)

    path = astar(grid, start, end)

    run = True
    while run:
        draw(WIN, path)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

    pygame.quit()

if __name__ == "__main__":
    main()