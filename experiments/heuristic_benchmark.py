
import math
import pandas as pd
from pathlib import Path
from experiments.heuristic_study import manhattan, euclidean, octile

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "heuristic_benchmark.csv"

# Test every pair of points on an 11 x 11 grid
points = [(r, c) for r in range(11) for c in range(11)]
heuristics = {
    "Manhattan": manhattan,
    "Euclidean": euclidean,
    "Octile": octile,
}

rows = []
for name, h in heuristics.items():
    overestimates = 0
    total = 0

    for a in points:
        for b in points:
            dx = abs(a[0] - b[0])
            dy = abs(a[1] - b[1])

            # Exact shortest-path cost with 8-direction movement
            actual_cost = max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)
            estimate = h(a, b)

            overestimates += estimate > actual_cost + 1e-9
            total += 1

    rows.append({
        "heuristic": name,
        "pairs_tested": total,
        "overestimates": overestimates,
        "admissible_on_test": overestimates == 0,
    })

df = pd.DataFrame(rows)
df.to_csv(OUT, index=False)
print(df.to_string(index=False))
print(f"\nResults saved to: {OUT}")
