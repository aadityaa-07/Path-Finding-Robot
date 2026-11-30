
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "results" / "multi_map_results.csv")

# Keep the latest result for each map, scenario and algorithm
df = df.drop_duplicates(
    ["map_type", "map", "scenario", "algorithm"], keep="last"
)

# Compare Weighted A* against ordinary A* for each map family
weighted = df[df["algorithm"].str.startswith("Weighted A*")].copy()
weighted["weight"] = weighted["algorithm"].str.extract(r"w=([\d.]+)").astype(float)

base = (
    df[df["algorithm"] == "A*"]
    .groupby(["map_type", "map", "scenario"])["path_cost"]
    .first()
    .rename("astar_cost")
    .reset_index()
)

weighted = weighted.merge(base, on=["map_type", "map", "scenario"])
weighted = weighted[weighted["weight"].isin([1, 1.5, 2, 3])]

weighted["extra_cost_pct"] = (
    (weighted["path_cost"] - weighted["astar_cost"])
    / weighted["astar_cost"].replace(0, float("nan"))
) * 100

summary = weighted.groupby("weight").agg(
    mean_runtime_ms=("runtime_ms", "mean"),
    mean_extra_cost_pct=("extra_cost_pct", "mean"),
).reset_index()

print(summary.round(3).to_string(index=False))

fig, ax1 = plt.subplots(figsize=(9, 5))
ax1.plot(summary["weight"], summary["mean_runtime_ms"], marker="o")
ax1.set_xlabel("Weighted A* heuristic weight")
ax1.set_ylabel("Mean runtime (ms)")
ax1.set_xticks([1, 1.5, 2, 3])
ax1.grid(alpha=0.3)

ax2 = ax1.twinx()
ax2.plot(
    summary["weight"], summary["mean_extra_cost_pct"],
    marker="s"
)
ax2.set_ylabel("Mean path-cost increase over A* (%)")

plt.title("Weighted A*: Speed vs Path Quality Across Six Map Families")
fig.tight_layout()

out = ROOT / "results" / "weighted_astar_tradeoff.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
summary.to_csv(ROOT / "results" / "weighted_astar_tradeoff.csv", index=False)
plt.show()

print("Graph saved to:", out)
