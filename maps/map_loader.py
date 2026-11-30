
from pathlib import Path
import matplotlib.pyplot as plt


def load_map(filename):
    with open(filename, "r") as f:
        lines = [line.rstrip("\n") for line in f]

    height = int(next(x.split()[1] for x in lines
                      if x.startswith("height ")))
    width = int(next(x.split()[1] for x in lines
                     if x.startswith("width ")))

    start = lines.index("map") + 1
    rows = lines[start:start + height]

    if len(rows) != height or any(len(r) != width for r in rows):
        raise ValueError("Map dimensions do not match")

    return [[0 if c in ".GS" else 1 for c in r] for r in rows]


def show_map(grid):
    plt.figure(figsize=(8, 6))
    plt.imshow(grid, cmap="gray_r", interpolation="nearest")
    plt.title("MovingAI: 8room_000.map")
    plt.xlabel("Column")
    plt.ylabel("Row")
    plt.show()


if __name__ == "__main__":
    file = Path(__file__).parent / "data" / "room-map" / "8room_000.map"
    grid = load_map(file)
    print(f"Map loaded: {len(grid)} rows x {len(grid[0])} columns")
    show_map(grid)
