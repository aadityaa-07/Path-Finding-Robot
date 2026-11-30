from main import astar


def test_open_grid():
    grid = [[0] * 5 for _ in range(5)]
    path, expanded, cost = astar(grid, (0, 0), (4, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert cost == 8


def test_obstacle_grid():
    grid = [[0] * 5 for _ in range(5)]
    grid[0][1] = 1

    path, expanded, cost = astar(grid, (0, 0), (0, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (0, 4)
    assert cost == 6


def test_unreachable_goal():
    grid = [[0] * 5 for _ in range(5)]

    for r in range(5):
        grid[r][2] = 1

    path, expanded, cost = astar(grid, (0, 0), (0, 4))

    assert path is None


def test_start_equals_goal():
    grid = [[0] * 5 for _ in range(5)]

    path, expanded, cost = astar(grid, (2, 2), (2, 2))

    assert path == [(2, 2)]
    assert cost == 0