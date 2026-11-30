
import math

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def euclidean(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def octile(a, b):
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    return max(dx, dy) + (math.sqrt(2) - 1) * min(dx, dy)


if __name__ == "__main__":
    start = (0, 0)
    goal = (3, 4)

    print("Heuristic comparison for", start, "to", goal)
    print("Manhattan:", manhattan(start, goal))
    print("Euclidean:", round(euclidean(start, goal), 3))
    print("Octile:", round(octile(start, goal), 3))

    optimal_cost = 3 * math.sqrt(2) + 1
    print("8-connected optimal cost:", round(optimal_cost, 3))

    for name, heuristic in [
        ("Manhattan", manhattan),
        ("Euclidean", euclidean),
        ("Octile", octile),
    ]:
        print(
            name,
            "admissible:",
            heuristic(start, goal) <= optimal_cost + 1e-9
        )

