
import math
import pytest
from algorithms.theta_star import theta_star


def test_open_grid():
    grid = [[0] * 5 for _ in range(5)]

    path, expanded, cost = theta_star(grid, (0, 0), (4, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert abs(cost - 4 * math.sqrt(2)) < 1e-6


def test_obstacle_grid():
    grid = [[0] * 5 for _ in range(5)]
    grid[2][2] = 1

    path, expanded, cost = theta_star(grid, (0, 0), (4, 4))

    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert all(grid[r][c] == 0 for r, c in path)


def test_unreachable_goal():
    grid = [[0] * 5 for _ in range(5)]

    for r in range(5):
        grid[r][2] = 1

    path, expanded, cost = theta_star(grid, (0, 0), (4, 4))

    assert path is None


def test_blocked_start():
    grid = [[0] * 5 for _ in range(5)]
    grid[0][0] = 1

    path, expanded, cost = theta_star(grid, (0, 0), (4, 4))

    assert path is None


def test_start_equals_goal():
    grid = [[0] * 5 for _ in range(5)]

    path, expanded, cost = theta_star(grid, (2, 2), (2, 2))

    assert path is not None
    assert path[0] == (2, 2)
    assert path[-1] == (2, 2)
    assert cost == 0
