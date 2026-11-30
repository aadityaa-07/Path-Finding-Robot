
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
RAW = RESULTS / "multi_map_results.csv"
SUMMARY = RESULTS / "multi_map_summary.csv"

df = pd.read_csv(RAW)

# Remove duplicate benchmark rows, if any
keys = ["map_type", "map", "scenario", "algorithm"]
df = df.drop_duplicates(subset=keys, keep="last")

# Save cleaned raw results
df.to_csv(RAW, index=False)

# Rebuild summary from the raw benchmark
summary = df.groupby(["map_type", "algorithm"]).agg(
    scenarios=("scenario", "nunique"),
    success_rate=("found", "mean"),
    mean_runtime_ms=("runtime_ms", "mean"),
    std_runtime_ms=("runtime_ms", "std"),
    mean_expanded=("nodes_expanded", "mean"),
    std_expanded=("nodes_expanded", "std"),
    mean_path_cost=("path_cost", "mean"),
    std_path_cost=("path_cost", "std"),
    mean_turns=("turns", "mean"),
    std_turns=("turns", "std"),
).reset_index()

summary.to_csv(SUMMARY, index=False)

# Plot all algorithms present in the data
algorithms = sorted(df["algorithm"].unique())
metrics = [
    ("mean_runtime_ms", "Mean Runtime (ms)"),
    ("mean_expanded", "Mean Nodes Expanded"),
    ("mean_path_cost", "Mean Path Cost"),
]

fig, axes = plt.subplots(1, 3, figsize=(19, 6))

for ax, (metric, title) in zip(axes, metrics):
    pivot = summary.pivot(
        index="map_type",
        columns="algorithm",
        values=metric,
    ).reindex(columns=algorithms)

    pivot.plot(kind="bar", ax=ax)
    ax.set_title(title)
    ax.set_xlabel("Map Family")
    ax.tick_params(axis="x", rotation=35)
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7)

fig.suptitle("Pathfinding Algorithm Comparison Across Six Map Families")
fig.tight_layout()

output = RESULTS / "multi_map_comparison.png"
fig.savefig(output, dpi=200, bbox_inches="tight")
plt.show()

print("Cleaned benchmark rows:", len(df))
print("Map families:", df["map_type"].nunique())
print("Algorithms:", algorithms)
print("Summary saved:", SUMMARY)
print("Graph saved:", output)
