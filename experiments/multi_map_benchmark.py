
from pathlib import Path
import sys
import time
import csv
from algorithms.theta_star import theta_star
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import astar, weighted_astar
from algorithms.dijkstra import dijkstra
from algorithms.bidirectional_astar import bidirectional_astar
from maps.map_loader import load_map

DATA = ROOT / "maps" / "data"
RESULTS = ROOT / "results" / "multi_map_results.csv"

MAPS = {
    "room": (
        DATA / "room-map" / "8room_000.map",
        DATA / "room-scen" / "8room_000.map.scen",
    ),
    "maze": (
        DATA / "maze-map" / "maze512-2-0.map",
        DATA / "maze-scen" / "maze512-2-0.map.scen",
    ),
    "random": (
        DATA / "random-map" / "random512-10-0.map",
        DATA / "random-scen" / "random512-10-0.map.scen",
    ),
    "dao": (
        DATA / "dao-map" / "arena.map",
        DATA / "dao-scen" / "arena.map.scen",
    ),
    "da2": (
        DATA / "da2-map" / "ht_mansion_n.map",
        DATA / "da2-scen" / "ht_mansion_n.map.scen",
    ),
    "sc1": (
        DATA / "sc1-map" / "Aftershock.map",
        DATA / "sc1-scen" / "Aftershock.map.scen",
    ),
}

def read_scenarios(filename, limit=50):
    scenarios = []

    with open(filename, "r") as file:
        for line in file:
            p = line.split()

            if len(p) >= 9 and p[0].isdigit():
                sx, sy, gx, gy = map(int, p[4:8])
                scenarios.append(((sy, sx), (gy, gx)))

                if len(scenarios) == limit:
                    break

    return scenarios
def count_turns(path):
    if path is None or len(path) < 3:
        return 0

    turns = 0
    previous = None

    for i in range(1, len(path)):
        dr = path[i][0] - path[i - 1][0]
        dc = path[i][1] - path[i - 1][1]

        direction = (
            0 if dr == 0 else (1 if dr > 0 else -1),
            0 if dc == 0 else (1 if dc > 0 else -1)
        )

        if previous is not None and direction != previous:
            turns += 1

        previous = direction

    return turns
def run_benchmark():
    RESULTS.parent.mkdir(parents=True, exist_ok=True)

    algorithms = [
        ("A*", lambda g, s, goal: astar(g, s, goal)),
        ("Dijkstra", lambda g, s, goal: dijkstra(g, s, goal)),
        ("Bidirectional A*", lambda g, s, goal: bidirectional_astar(g, s, goal)),
        ("Theta*", lambda g, s, goal: theta_star(g, s, goal)),
    ]

    for weight in [1, 1.5, 2, 3]:
        algorithms.append((
            f"Weighted A* (w={weight})",
            lambda g, s, goal, w=weight: weighted_astar(g, s, goal, w)
        ))

    new_file = not RESULTS.exists()

    with open(RESULTS, "a", newline="") as file:
        writer = csv.writer(file)

        if new_file:
            writer.writerow([
                "map_type", "map", "scenario", "algorithm",
                "runtime_ms", "nodes_expanded", "path_cost", "turns", "found"
            ])

        for map_type, (map_file, scen_file) in MAPS.items():
            print(f"\nTesting map family: {map_type}")

            grid = load_map(map_file)
            scenarios = read_scenarios(scen_file)

            for index, (start, goal) in enumerate(scenarios, 1):
                for name, algorithm in algorithms:
                    begin = time.perf_counter()
                    path, expanded, cost = algorithm(grid, start, goal)
                    runtime = (time.perf_counter() - begin) * 1000
                    turns = count_turns(path)

                    writer.writerow([
                        map_type, map_file.name, index, name,
                        runtime, expanded, cost, turns, path is not None
                    ])

            print(f"Completed {len(scenarios)} scenarios.")


if __name__ == "__main__":
    run_benchmark()
