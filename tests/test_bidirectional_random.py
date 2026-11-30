
import random

from algorithms.bidirectional_astar import bidirectional_astar
from algorithms.dijkstra import dijkstra


def test_bidirectional_astar_random_grids():
    random.seed(42)

    for case in range(200):
        size = random.randint(10, 30)

        grid = [
            [0 if random.random() > 0.25 else 1 for _ in range(size)]
            for _ in range(size)
        ]

        start = (0, 0)
        goal = (size - 1, size - 1)

        grid[0][0] = 0
        grid[-1][-1] = 0

        path, _, cost = bidirectional_astar(grid, start, goal)
        _, _, expected = dijkstra(grid, start, goal)

        if expected == float("inf"):
            assert path is None, f"Case {case}: unexpected path"
        else:
            assert path is not None, f"Case {case}: missing path"
            assert path[0] == start
            assert path[-1] == goal
            assert cost == expected, f"Case {case}: cost mismatch"
