
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "results" / "astar_results.csv")

metrics = ["runtime_ms", "nodes_expanded", "path_cost"]
for col in metrics:
    df[col] = pd.to_numeric(df[col], errors="coerce")

means = df.groupby("algorithm")[metrics].mean()

fig, axes = plt.subplots(1, 3, figsize=(16, 5))

for ax, metric in zip(axes, metrics):
    means[metric].plot(kind="bar", ax=ax)
    ax.set_title(metric.replace("_", " ").title())
    ax.set_xlabel("Algorithm")
    ax.tick_params(axis="x", labelrotation=45)
    ax.grid(axis="y", alpha=0.3)

fig.suptitle("Pathfinding Algorithm Comparison")
fig.tight_layout()

out = root / "results" / "algorithm_comparison.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
plt.show()

print("Graph saved to:", out)
