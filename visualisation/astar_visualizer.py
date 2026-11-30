
import heapq
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.animation import FuncAnimation
from maps.map_loader import load_map

def astar_visualizer(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    heuristic = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    queue = [(heuristic(start), 0, start)]
    costs = {start: 0}
    parents = {}
    closed = set()
    frames = []

    while queue:
        _, g, current = heapq.heappop(queue)

        if g != costs.get(current):
            continue
        if current in closed:
            continue

        closed.add(current)
        frames.append((set(closed), []))

        if current == goal:
            path = [current]
            while current in parents:
                current = parents[current]
                path.append(current)
            path.reverse()
            frames.append((set(closed), path))
            break

        r, c = current
        for dr, dc in directions:
            nxt = (r + dr, c + dc)
            nr, nc = nxt

            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == 1:
                continue

            new_g = g + 1
            if new_g < costs.get(nxt, float("inf")):
                costs[nxt] = new_g
                parents[nxt] = current
                heapq.heappush(
                    queue, (new_g + heuristic(nxt), new_g, nxt)
                )

    if not frames or frames[-1][1] == []:
        frames.append((set(closed), []))

    fig, ax = plt.subplots(figsize=(8, 7))

    cmap = ListedColormap([
        "white", "black", "lightskyblue", "gold", "limegreen"
    ])

    display = [row[:] for row in grid]
    image = ax.imshow(
        display,
        cmap=cmap,
        vmin=0,
        vmax=4,
        interpolation="nearest",
        animated=False
    )

    def update(frame_index):
        explored, path = frames[frame_index]
        display = [row[:] for row in grid]

        for r, c in explored:
            display[r][c] = 2

        for r, c in path:
            display[r][c] = 3

        display[start[0]][start[1]] = 4
        display[goal[0]][goal[1]] = 4

        image.set_data(display)
        ax.set_title(
            f"A* Expansion — Frame {frame_index + 1}/{len(frames)}"
        )
        return [image]

    ax.set_xlabel("Column")
    ax.set_ylabel("Row")
    ax.set_xlim(-1, 70)
    ax.set_ylim(70, -1)
    ax.set_aspect("equal")

    animation = FuncAnimation(
        fig,
        update,
        frames=len(frames),
        interval=30,
        blit=False,
        repeat=False,
        cache_frame_data=False
    )

    plt.tight_layout()
    plt.show()
    return animation

if __name__ == "__main__":
    map_file = "maps/data/room-map/64room_009.map"
    grid = load_map(map_file)

    start = (10, 10)
    goal = (50, 50)

    if grid[start[0]][start[1]] == 1 or grid[goal[0]][goal[1]] == 1:
        print("Start or goal is blocked. Choose open cells.")
    else:
        print(f"Demo map: {map_file}")
        print(f"Map dimensions: {len(grid)} rows x {len(grid[0])} columns")
        print(f"Start: {start} | Goal: {goal}")
        astar_visualizer(grid, start, goal)

