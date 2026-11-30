
import heapq
import math


def theta_star(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1),
                  (1, 1), (1, -1), (-1, 1), (-1, -1)]

    def clear(a, b):
        x0, y0 = a[1], a[0]
        x1, y1 = b[1], b[0]
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy

        while True:
            if grid[y0][x0] == 1:
                return False
            if (x0, y0) == (x1, y1):
                return True
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        return None, 0, float("inf")

    g = {start: 0.0}
    parent = {start: start}
    queue = [(dist(start, goal), 0.0, start)]
    closed = set()
    expanded = 0

    while queue:
        _, cost, current = heapq.heappop(queue)

        if current in closed or cost != g.get(current):
            continue

        closed.add(current)
        expanded += 1

        if current == goal:
            path = []
            node = goal
            while node != start:
                path.append(node)
                node = parent[node]
            path.append(start)
            path.reverse()
            return path, expanded, g[goal]

        r, c = current
        for dr, dc in directions:
            nxt = (r + dr, c + dc)
            nr, nc = nxt

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == 1 or nxt in closed:
                continue

            # Theta* can connect a neighbor to the current node's parent
            ancestor = parent[current]
            if clear(ancestor, nxt):
                candidate_parent = ancestor
                new_cost = g[ancestor] + dist(ancestor, nxt)
            elif clear(current, nxt):
                candidate_parent = current
                new_cost = g[current] + dist(current, nxt)
            else:
                continue

            if new_cost < g.get(nxt, float("inf")):
                g[nxt] = new_cost
                parent[nxt] = candidate_parent
                heapq.heappush(
                    queue, (new_cost + dist(nxt, goal), new_cost, nxt)
                )

    return None, expanded, float("inf")
