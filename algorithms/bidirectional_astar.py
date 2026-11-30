
import heapq
from math import inf


def bidirectional_astar(grid, start, goal):
    if start == goal:
        return [start], 0, 0

    rows, cols = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def h(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    fronts = [
        [(h(start, goal), 0, start)],
        [(h(goal, start), 0, goal)]
    ]
    costs = [{start: 0}, {goal: 0}]
    parents = [{}, {}]
    expanded = 0
    best, meet = inf, None

    while fronts[0] and fronts[1]:
        side = 0 if fronts[0][0][0] <= fronts[1][0][0] else 1
        _, g, cur = heapq.heappop(fronts[side])

        if g != costs[side].get(cur):
            continue

        expanded += 1

        if cur in costs[1 - side]:
            total = g + costs[1 - side][cur]
            if total < best:
                best, meet = total, cur

        r, c = cur
        for dr, dc in directions:
            nxt = (r + dr, c + dc)
            nr, nc = nxt

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == 1:
                continue

            ng = g + 1
            if ng < costs[side].get(nxt, inf):
                costs[side][nxt] = ng
                parents[side][nxt] = cur
                priority = ng + h(nxt, goal if side == 0 else start)
                heapq.heappush(fronts[side], (priority, ng, nxt))

                if nxt in costs[1 - side]:
                    total = ng + costs[1 - side][nxt]
                    if total < best:
                        best, meet = total, nxt

        # Stop only when a proven lower bound reaches the best path cost.
        if meet is not None:
            min_g = [
                min((item[1] for item in front
                     if item[1] == costs[i].get(item[2])), default=inf)
                for i, front in enumerate(fronts)
            ]
            if min_g[0] + min_g[1] >= best:
                break

    if meet is None:
        return None, expanded, inf

    left = []
    cur = meet
    while cur in parents[0]:
        left.append(cur)
        cur = parents[0][cur]
    left.append(start)
    left.reverse()

    right = []
    cur = meet
    while cur in parents[1]:
        cur = parents[1][cur]
        right.append(cur)

    return left + right, expanded, best
