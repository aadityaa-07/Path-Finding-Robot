from algorithms.bidirectional_astar import bidirectional_astar
from algorithms.dijkstra import dijkstra
import csv
import heapq
import time
from pathlib import Path

import matplotlib.pyplot as plt
from maps.map_loader import load_map

ROOT = Path(__file__).parent
MAP_FILE = ROOT / "maps" / "data" / "room-map" / "8room_000.map"
SCEN_FILE = ROOT / "maps" / "data" / "room-scen" / "8room_000.map.scen"




def read_scenarios(filename, limit=10):
    scenarios = []

    with open(filename, "r") as f:
        for line in f:
            p = line.split()

            if len(p) >= 9 and p[0].isdigit():
                sx, sy, gx, gy = map(int, p[4:8])
                scenarios.append(((sy, sx), (gy, gx)))

                if len(scenarios) >= limit:
                    break

    if not scenarios:
        raise ValueError("No scenarios found")

    return scenarios




def astar(grid, start, goal):
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
    pq = [(h(start), 0, start)]
    cost = {start: 0}
    parent = {}
    expanded = 0
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while pq:
        _, g, cur = heapq.heappop(pq)

        if g != cost.get(cur):
            continue

        expanded += 1

        if cur == goal:
            path = [cur]
            while cur in parent:
                cur = parent[cur]
                path.append(cur)
            return path[::-1], expanded, g

        r, c = cur
        for dr, dc in directions:
            nxt = (r + dr, c + dc)
            nr, nc = nxt

            if not (0 <= nr < len(grid) and
                    0 <= nc < len(grid[0])):
                continue
            if grid[nr][nc] == 1:
                continue

            new_cost = g + 1
            if new_cost < cost.get(nxt, float("inf")):
                cost[nxt] = new_cost
                parent[nxt] = cur
                heapq.heappush(pq, (new_cost + h(nxt),
                                    new_cost, nxt))

    return None, expanded, float("inf")



def weighted_astar(grid, start, goal, weight=1.0):
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])
    pq = [(weight * h(start), 0, start)]
    cost = {start: 0}
    parent = {}
    expanded = 0
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while pq:
        _, g, cur = heapq.heappop(pq)

        if g != cost.get(cur):
            continue

        expanded += 1

        if cur == goal:
            path = [cur]
            while cur in parent:
                cur = parent[cur]
                path.append(cur)
            return path[::-1], expanded, g

        r, c = cur
        for dr, dc in directions:
            nxt = (r + dr, c + dc)
            nr, nc = nxt

            if not (0 <= nr < len(grid) and
                    0 <= nc < len(grid[0])):
                continue
            if grid[nr][nc] == 1:
                continue

            ng = g + 1
            if ng < cost.get(nxt, float("inf")):
                cost[nxt] = ng
                parent[nxt] = cur
                heapq.heappush(
                    pq, (ng + weight * h(nxt), ng, nxt)
                )

    return None, expanded, float("inf")


def save_result(algorithm, map_name, scenario_index, start, goal,
                expanded, runtime_ms, path, cost):
    output = ROOT / "results" / "astar_results.csv"
    output.parent.mkdir(parents=True, exist_ok=True)

    turns = 0
    if path:
        for i in range(2, len(path)):
            d1 = (path[i-1][0] - path[i-2][0],
                  path[i-1][1] - path[i-2][1])
            d2 = (path[i][0] - path[i-1][0],
                  path[i][1] - path[i-1][1])
            if d1 != d2:
                turns += 1

    columns = [
        "algorithm", "map", "scenario_index", "start", "goal",
        "nodes_expanded", "runtime_ms", "path_cost", "turns"
    ]

    new_file = not output.exists() or output.stat().st_size == 0

    with open(output, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        if new_file:
            writer.writeheader()
        writer.writerow({
            "algorithm": algorithm,
            "map": map_name,
            "scenario_index": scenario_index,
            "start": start,
            "goal": goal,
            "nodes_expanded": expanded,
            "runtime_ms": round(runtime_ms, 6),
            "path_cost": cost if path else "",
            "turns": turns if path else ""
        })

    print("Results saved to:", output)



def main():
    grid = load_map(MAP_FILE)
    scenarios = read_scenarios(SCEN_FILE, limit=50)

    print("Map:", MAP_FILE.name)
    print("Running", len(scenarios), "scenarios with all algorithms...\n")

    for index, (start, goal) in enumerate(scenarios):
        for name, point in [("Start", start), ("Goal", goal)]:
            r, c = point
            if not (0 <= r < len(grid) and 0 <= c < len(grid[0])):
                raise ValueError(f"{name} outside map: {point}")
            if grid[r][c] == 1:
                raise ValueError(f"{name} on blocked cell: {point}")

        algorithms = [
            ("Bidirectional A*", bidirectional_astar),
            ("A*", astar),
            ("Dijkstra", dijkstra),
        ]
        for weight in [1, 1.5, 2, 3]:
             algorithms.append((
                 f"Weighted A* (w={weight})",
                 lambda grid, start, goal, w=weight:
                    weighted_astar(grid, start, goal, w)
             ))
        for algorithm_name, algorithm in algorithms:


            begin = time.perf_counter()
            path, expanded, cost = algorithm(grid, start, goal)
            runtime_ms = (time.perf_counter() - begin) * 1000

            save_result(
                algorithm_name, MAP_FILE.name, index, start, goal,
                expanded, runtime_ms, path, cost
            )

            print(
                f"Scenario {index} | {algorithm_name}: "
                f"found={path is not None}, "
                f"expanded={expanded}, "
                f"runtime={runtime_ms:.4f} ms, "
                f"cost={cost if path else 'N/A'}"
            )

    print("\nBenchmark complete!")
    print("CSV:", ROOT / "results" / "astar_results.csv")


if __name__ == "__main__":
    main()




