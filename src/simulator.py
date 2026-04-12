import matplotlib
matplotlib.use('Agg')

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random
import os
import sys
from PIL import Image
from src.astar import astar


class Simulator:
    def __init__(self, size, obstacle_count):
        self.size = size
        self.grid = np.zeros((size, size))

        self.start = (0, 0)
        self.goal = (size - 1, size - 1)
        self.agent_pos = self.start
        self.reached = False

        self.add_obstacles(obstacle_count)

    def add_obstacles(self, num):
        for _ in range(num):
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)

            if (x, y) != self.start and (x, y) != self.goal:
                self.grid[x][y] = 1

    def move_obstacles(self):
        new_grid = np.zeros_like(self.grid)

        for x in range(self.size):
            for y in range(self.size):
                if self.grid[x][y] == 1:
                    dx, dy = random.choice([(0,1),(1,0),(0,-1),(-1,0)])
                    nx, ny = x + dx, y + dy

                    if 0 <= nx < self.size and 0 <= ny < self.size:
                        if (nx, ny) not in [self.start, self.goal, self.agent_pos]:
                            new_grid[nx][ny] = 1
                    else:
                        new_grid[x][y] = 1

        self.grid = new_grid

    def update(self, frame):
        if self.reached:
            return

        plt.cla()

        self.move_obstacles()

        path = astar(self.grid, self.agent_pos, self.goal)

        if path and len(path) > 1:
            self.agent_pos = path[1]

        plt.imshow(self.grid, cmap='gray')

        plt.scatter(self.agent_pos[1], self.agent_pos[0], color='blue', s=100, label="Agent")

        if path:
            x, y = zip(*path)
            plt.plot(y, x, color='cyan', linestyle='--')

        plt.scatter(self.goal[1], self.goal[0], color='red', s=100, label="Goal")

        plt.title("Real-Time Autonomous Navigation")
        plt.legend()

        if self.agent_pos == self.goal:
            self.reached = True
            print("✅ Goal Reached!")
            self.ani.event_source.stop()

    def run(self):
        os.makedirs("outputs/videos", exist_ok=True)
        os.makedirs("outputs/images", exist_ok=True)

        initial_path = astar(self.grid, self.start, self.goal)

        plt.figure()
        plt.imshow(self.grid, cmap='gray')

        plt.scatter(self.start[1], self.start[0], color='green', s=100, label="Start")
        plt.scatter(self.goal[1], self.goal[0], color='red', s=100, label="Goal")
        plt.scatter(self.agent_pos[1], self.agent_pos[0], color='blue', s=100, label="Agent")

        if initial_path:
            x, y = zip(*initial_path)
            plt.plot(y, x, color='cyan', linestyle='--', label="Path")

        plt.title("Initial Environment with Path")
        plt.legend()
        plt.savefig("outputs/images/initial_state.png")
        plt.close()

        print("🖼️ Initial image with path saved!")

        fig = plt.figure()

        self.ani = animation.FuncAnimation(
            fig,
            self.update,
            frames=100,
            interval=300,
            cache_frame_data=False
        )

        output_path = os.path.abspath("outputs/videos/simulation.gif")

        print("⏳ Generating simulation... please wait")
        self.ani.save(output_path, writer='pillow', fps=5)

        plt.close(fig)

        print(f"✅ Simulation saved at: {output_path}")

        import time
        timeout = 10
        while not os.path.exists(output_path) and timeout > 0:
            time.sleep(1)
            timeout -= 1

        if os.path.exists(output_path):
            if sys.platform == "win32":
                os.startfile(output_path)
            elif sys.platform == "darwin":
                os.system(f"open {output_path}")
            else:
                os.system(f"xdg-open {output_path}")
        else:
            print("❌ GIF not found after saving!")

        plt.figure()
        plt.imshow(self.grid, cmap='gray')

        plt.scatter(self.start[1], self.start[0], color='green', s=100, label="Start")
        plt.scatter(self.goal[1], self.goal[0], color='red', s=100, label="Goal")
        plt.scatter(self.agent_pos[1], self.agent_pos[0], color='blue', s=100, label="Agent")

        plt.title("Final Environment")
        plt.legend()
        plt.savefig("outputs/images/final_state.png")
        plt.close()

        print("🖼️ Final image saved (no path)!")

        initial = Image.open("outputs/images/initial_state.png")
        final = Image.open("outputs/images/final_state.png")

        fig, axs = plt.subplots(1, 2, figsize=(10, 5))

        axs[0].imshow(initial)
        axs[0].set_title("Initial (With Path)")
        axs[0].axis("off")

        axs[1].imshow(final)
        axs[1].set_title("Final (No Path)")
        axs[1].axis("off")

        plt.tight_layout()
        plt.savefig("outputs/images/comparison.png")
        plt.close()

        print("🆚 Comparison image saved!")


if __name__ == "__main__":
    sim = Simulator(size=20, obstacle_count=60)
    sim.run()
