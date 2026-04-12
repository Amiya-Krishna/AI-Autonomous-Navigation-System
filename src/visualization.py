import matplotlib
matplotlib.use('Agg')  

import matplotlib.pyplot as plt
import os

def visualize(grid, path, start, goal):
    plt.figure(figsize=(6,6))
    plt.imshow(grid, cmap='gray')

    if path:
        x, y = zip(*path)
        plt.plot(y, x, color='blue', linewidth=2)

    plt.scatter(start[1], start[0], color='green', label="Start", s=100)
    plt.scatter(goal[1], goal[0], color='red', label="Goal", s=100)

    plt.legend()
    plt.title("Autonomous Navigation")

    os.makedirs("outputs/images", exist_ok=True)

    output_path = "outputs/images/navigation_result.png"
    plt.savefig(output_path)

    print(f"✅ Output saved at: {output_path}")