
from collections import deque

# Grid environment
grid = [
    ['A', '.', '.', '#', '.'],
    ['.', '#', '.', '#', '.'],
    ['.', '#', '.', '.', '.'],
    ['.', '.', '#', '#', '.'],
    ['#', '.', '.', '.', 'G']
]

ROWS = len(grid)
COLS = len(grid[0])

start = (0, 0)
goal = (4, 4)

# Possible movements: Up, Down, Left, Right
moves = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]


def valid(pos):
    r, c = pos

    return (
        0 <= r < ROWS and
        0 <= c < COLS and
        grid[r][c] != '#'
    )


def distance(pos):
    return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])


# GREEDY SEARCH
def greedy_search():

    current = start
    visited = {start}
    path = [start]

    while current != goal:

        neighbours = []

        for dr, dc in moves:
            nxt = (current[0] + dr,
                   current[1] + dc)

            if valid(nxt) and nxt not in visited:
                neighbours.append(nxt)

        if not neighbours:
            return None

        # Select nearest neighbour to goal
        current = min(neighbours, key=distance)

        visited.add(current)
        path.append(current)

    return path


# BREADTH FIRST SEARCH
def bfs_search():

    queue = deque([[start]])
    visited = {start}

    while queue:

        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        for dr, dc in moves:

            nxt = (
                current[0] + dr,
                current[1] + dc
            )

            if valid(nxt) and nxt not in visited:

                visited.add(nxt)
                queue.append(path + [nxt])

    return None


# DISPLAY GRID AND PATH
def display_path(path, algorithm):

    print("\n", algorithm)

    if path is None:
        print("No path found!")
        return

    result = [row.copy() for row in grid]

    for r, c in path:
        if result[r][c] not in ['A', 'G']:
            result[r][c] = '*'

    for row in result:
        print(" ".join(row))

    print("Path:", path)
    print("Path length:", len(path) - 1)


# Execute both algorithms
greedy_path = greedy_search()
bfs_path = bfs_search()

display_path(greedy_path, "GREEDY SEARCH")
display_path(bfs_path, "BREADTH FIRST SEARCH")
