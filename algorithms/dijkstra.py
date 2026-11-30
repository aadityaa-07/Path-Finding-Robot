
import heapq


def dijkstra(grid, start, goal):
    queue = [(0, start)]
    cost = {start: 0}
    parent = {}
    expanded = 0

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    while queue:
        g, cur = heapq.heappop(queue)

        if g != cost[cur]:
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
                heapq.heappush(queue, (new_cost, nxt))

    return None, expanded, float("inf")
