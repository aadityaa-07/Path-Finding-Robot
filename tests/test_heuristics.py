
import math
from experiments.heuristic_study import manhattan, euclidean, octile

def exact_8_connected_cost(a, b):
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    return max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)

pairs = [
    ((0, 0), (x, y))
    for x in range(11)
    for y in range(11)
]

heuristics = {
    "Manhattan": manhattan,
    "Euclidean": euclidean,
    "Octile": octile,
}

for name, heuristic in heuristics.items():
    overestimates = sum(
        heuristic(a, b) > exact_8_connected_cost(a, b) + 1e-9
        for a, b in pairs
    )
    print(f"{name}: overestimates = {overestimates}/{len(pairs)}")

print("Heuristic admissibility test completed.")
