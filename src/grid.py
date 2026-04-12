import numpy as np
import random

class Grid:
    def __init__(self, size):
        self.size = size
        self.grid = np.zeros((size, size))

    def add_obstacles(self, num):
        for _ in range(num):
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            self.grid[x][y] = 1

    def is_obstacle(self, node):
        return self.grid[node[0]][node[1]] == 1