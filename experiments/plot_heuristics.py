
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
file = ROOT / "results" / "heuristic_benchmark.csv"
df = pd.read_csv(file)

fig, ax = plt.subplots(figsize=(9, 5))

ax.bar(df["heuristic"], df["overestimates"])
ax.set_title("Heuristic Admissibility — 8-Direction Grid")
ax.set_xlabel("Heuristic")
ax.set_ylabel("Number of Overestimates")
ax.grid(axis="y", alpha=0.3)

fig.tight_layout()
out = ROOT / "results" / "heuristic_admissibility.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
plt.show()

print("Graph saved to:", out)
