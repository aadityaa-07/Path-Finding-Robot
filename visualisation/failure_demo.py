
from maps.map_loader import load_map
from main import astar

map_file = "maps/data/sc1-map/Sirocco.map"
grid = load_map(map_file)

start = (449, 13)

# Automatically select a blocked cell as the goal
goal = next(
    (r, c)
    for r in range(len(grid))
    for c in range(len(grid[0]))
    if grid[r][c] == 1
)

print("Failure Test - Unreachable Goal")
print("Start:", start)
print("Goal:", goal)

start_blocked = grid[start[0]][start[1]] == 1
goal_blocked = grid[goal[0]][goal[1]] == 1

print("Start is blocked:", start_blocked)
print("Goal is blocked:", goal_blocked)

# Validate before starting the search
if start_blocked or goal_blocked:
    path = None
    expanded = 0
    cost = float("inf")

    print("\nExpected result: No path found.")
    print("Nodes expanded:", expanded)
    print("Failure reason: Start or goal is inside an obstacle.")

else:
    path, expanded, cost = astar(grid, start, goal)

    if path is None:
        print("\nExpected result: No path found.")
        print("Nodes expanded:", expanded)
        print("Failure reason: No valid route exists.")
    else:
        print("\nPath found:", len(path))
        print("Path cost:", cost)
