
import pytest

from main import astar, weighted_astar


@pytest.fixture
def grid():
    return [
        [0, 0, 0, 0, 0],
        [1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0],
    ]


def test_astar_optimal_path(grid):
    start, goal = (0, 0), (4, 4)

    path, expanded, cost = astar(grid, start, goal)

    assert path is not None
    assert path[0] == start
    assert path[-1] == goal
    assert cost == len(path) - 1


@pytest.mark.parametrize("weight", [1, 1.5, 2, 3])
def test_weighted_astar_path(grid, weight):
    start, goal = (0, 0), (4, 4)

    path, expanded, cost = weighted_astar(
        grid, start, goal, weight=weight
    )

    assert path is not None
    assert path[0] == start
    assert path[-1] == goal
    assert cost == len(path) - 1

    for a, b in zip(path, path[1:]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
