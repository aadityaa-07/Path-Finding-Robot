
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "results" / "astar_results.csv")
df = df.drop_duplicates(["algorithm", "scenario_index"], keep="last")

costs = df.pivot(
    index="scenario_index",
    columns="algorithm",
    values="path_cost"
)

astar = costs["A*"]
rows = []

for name in [
    "Weighted A* (w=1.5)",
    "Weighted A* (w=2)",
    "Weighted A* (w=3)"
]:
    diff = costs[name] - astar
    rows.append({
        "algorithm": name,
        "scenarios": diff.notna().sum(),
        "longer_paths": (diff > 0).sum(),
        "percent_longer": (diff > 0).mean() * 100,
        "mean_extra_cost": diff.mean()
    })

result = pd.DataFrame(rows)
out = root / "results" / "weighted_astar_analysis.csv"
result.to_csv(out, index=False)

print(result.round(3).to_string(index=False))
print("\nSaved to:", out)
