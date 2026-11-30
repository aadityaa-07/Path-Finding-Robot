
import random
from main import weighted_astar
from algorithms.dijkstra import dijkstra

random.seed(42)

for case in range(200):
    n = 10
    grid = [
        [0 if random.random() > 0.25 else 1 for _ in range(n)]
        for _ in range(n)
    ]
    start, goal = (0, 0), (n - 1, n - 1)
    grid[0][0] = grid[-1][-1] = 0

    _, _, optimal = dijkstra(grid, start, goal)

    for w in [1, 1.5, 2, 3]:
        path, expanded, cost = weighted_astar(
            grid, start, goal, weight=w
        )

        if optimal == float("inf"):
            assert path is None, f"Case {case}, weight {w}: unexpected path"
        else:
            assert path is not None, f"Case {case}, weight {w}: missing path"
            assert cost == len(path) - 1
            assert cost >= optimal, f"Case {case}, weight {w}: non-optimal below Dijkstra"

print("All 200 randomized Weighted A* tests passed!")
