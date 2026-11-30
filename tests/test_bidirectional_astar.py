
from math import inf

from algorithms.bidirectional_astar import bidirectional_astar
from algorithms.dijkstra import dijkstra


def test_bidirectional_astar():
    grids = [
        [
            [0, 0, 0, 0],
            [1, 1, 0, 1],
            [0, 0, 0, 0],
            [0, 1, 1, 0],
        ],
        [
            [0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [1, 1, 1, 1, 0],
            [0, 0, 0, 0, 0],
        ],
        [
            [0, 1, 0],
            [1, 1, 0],
            [0, 1, 0],
        ],
    ]

    for grid in grids:
        start = (0, 0)
        goal = (len(grid) - 1, len(grid[0]) - 1)

        path, expanded, cost = bidirectional_astar(
            grid, start, goal
        )
        _, _, expected_cost = dijkstra(grid, start, goal)

        if expected_cost == inf:
            assert path is None
        else:
            assert path is not None
            assert path[0] == start
            assert path[-1] == goal
            assert cost == expected_cost
