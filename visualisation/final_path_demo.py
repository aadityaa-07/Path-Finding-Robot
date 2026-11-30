
import matplotlib.pyplot as plt
from maps.map_loader import load_map
from main import astar

map_file = "maps/data/sc1-map/Sirocco.map"
grid = load_map(map_file)

start = (449, 13)
goal = (102, 758)

path, expanded, cost = astar(grid, start, goal)

if path is None:
    print("No path found.")
else:
    print("Path found!")
    print("Path cells:", len(path))
    print("Nodes expanded:", expanded)
    print("Path cost:", cost)

    # Display the complete unseen map
    r0, r1 = 0, len(grid)
    c0, c1 = 0, len(grid[0])
    crop = [row[c0:c1] for row in grid[r0:r1]]

    plt.figure(figsize=(9, 8))
    plt.imshow(crop, cmap="gray_r", origin="upper",
                interpolation="nearest", vmin=0, vmax=1)
    plt.xticks(range(0, len(crop[0]), 100))
    plt.yticks(range(0, len(crop), 100))
    plt.grid(True, alpha=0.2)

    rows = [r-r0 for r, c in path]
    cols = [c-c0 for r, c in path]
    plt.plot(cols, rows, linewidth=2, label="A* path")
    plt.scatter(start[1]-c0, start[0]-r0,
                marker="o", s=100, label="Start")
    plt.scatter(goal[1]-c0, goal[0]-r0,
                marker="*", s=180, label="Goal")

    plt.title("A* Path on Unseen Map - Sirocco")
    plt.xlabel("Column")
    plt.ylabel("Row")
    plt.legend()
    plt.tight_layout()
    plt.savefig("results/d10_final_path.png", dpi=200)
    print("Image saved to results/d10_final_path.png")
    plt.show()
