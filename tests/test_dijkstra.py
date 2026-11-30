
from algorithms.dijkstra import dijkstra


def test_dijkstra_path():
    grid = [
        [0, 0, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 0],
        [0, 1, 1, 0]
    ]

    path, expanded, cost = dijkstra(grid, (0, 0), (3, 3))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (3, 3)
    assert cost == len(path) - 1
