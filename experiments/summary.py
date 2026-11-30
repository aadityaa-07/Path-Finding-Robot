
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent.parent
file = root / "results" / "astar_results.csv"
df = pd.read_csv(file)

metrics = ["runtime_ms", "nodes_expanded", "path_cost"]

for col in metrics:
    df[col] = pd.to_numeric(df[col], errors="coerce")

summary = df.groupby("algorithm")[metrics].agg(["mean", "std", "min", "max"])

print("\nA* vs Dijkstra — Benchmark Summary")
print(summary.round(4))

out = root / "results" / "algorithm_summary.csv"
summary.to_csv(out)
print("\nSummary saved to:", out)
