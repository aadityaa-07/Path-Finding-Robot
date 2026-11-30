from pathlib import Path
import matplotlib.pyplot as plt
from maps.map_loader import load_map

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "maps" / "data"

maps = [
    ("Room Map", DATA / "room-map" / "8room_000.map"),
    ("Maze Map", DATA / "maze-map" / "maze512-1-0.map"),
    ("Random Map", DATA / "random-map" / "random512-10-0.map")
]

fig, axes = plt.subplots(1, 3, figsize=(15, 6))

for ax, (title, filename) in zip(axes, maps):
    grid = load_map(filename)
    ax.imshow(grid, cmap="gray_r", interpolation="nearest")
    ax.set_title(title)
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")

plt.tight_layout()

output = ROOT / "results" / "D2_three_maps.png"
plt.savefig(output, dpi=200, bbox_inches="tight")

print("Saved:", output)
plt.show()