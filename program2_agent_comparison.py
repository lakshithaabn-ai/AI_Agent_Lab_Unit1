
from collections import deque

# Three different grid scenarios
scenarios = {
    "Scenario 1 - Open Path": [
        "A....",
        ".#...",
        "...#.",
        ".....",
        "....G"
    ],

    "Scenario 2 - More Obstacles": [
        "A.#..",
        ".#.#.",
        "...#.",
        ".#...",
        "...#G"
    ],

    "Scenario 3 - Narrow Path": [
        "A#...",
        ".#.#.",
        "...#.",
        "##...",
        "....G"
    ]
}

moves = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

def find_positions(grid):

    start = None
    goal = None

    for r in range(len(grid)):
        for c in range(len(grid[0])):

            if grid[r][c] == 'A':
                start = (r, c)

            elif grid[r][c] == 'G':
                goal = (r, c)

    return start, goal

def valid(grid, pos):

    r, c = pos

    return (
        0 <= r < len(grid)
        and 0 <= c < len(grid[0])
        and grid[r][c] != '#'
    )

def manhattan(pos, goal):

    return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

# RULE-BASED REACTIVE AGENT
def reactive_agent(grid, start, goal):

    current = start
    visited = {start}
    path = [start]
    trace = []

    step = 1

    while current != goal:

        neighbours = []

        for dr, dc in moves:

            nxt = (
                current[0] + dr,
                current[1] + dc
            )

            if valid(grid, nxt) and nxt not in visited:
                neighbours.append(nxt)

        if not neighbours:

            trace.append("No valid move. Agent stopped.")
            break

        # Rule: Choose the available cell closest to goal
        next_pos = min(
            neighbours,
            key=lambda p: manhattan(p, goal)
        )

        trace.append(
            f"Step {step}: At {current}, "
            f"selected {next_pos} using nearest-goal rule"
        )

        current = next_pos
        visited.add(current)
        path.append(current)

        step += 1

    return path, trace

# DELIBERATIVE AGENT
def deliberative_agent(grid, start, goal):

    queue = deque([[start]])
    visited = {start}

    trace = []

    trace.append("Agent starts planning using BFS.")

    while queue:

        path = queue.popleft()
        current = path[-1]

        trace.append(
            f"Exploring position {current}"
        )

        if current == goal:

            trace.append("Goal found. Complete plan generated.")

            for i, position in enumerate(path):
                trace.append(
                    f"Plan Step {i + 1}: Move to {position}"
                )

            return path, trace

        for dr, dc in moves:

            nxt = (
                current[0] + dr,
                current[1] + dc
            )

            if valid(grid, nxt) and nxt not in visited:

                visited.add(nxt)
                queue.append(path + [nxt])

    trace.append("No path to goal exists.")

    return None, trace

# DISPLAY RESULTS
def display_results(name, grid, agent_name, path, trace):

    print("\n" + "=" * 55)
    print(name)
    print(agent_name)
    print("=" * 55)

    print("\nDecision Trace:")

    for item in trace:
        print(item)

    print("\nFinal Path:")

    if path is None:
        print("No path found!")
        return

    for position in path:
        print(position, end=" -> ")

    print("GOAL")

    print("Total moves:", len(path) - 1)

    result = [list(row) for row in grid]

    for r, c in path:
        if result[r][c] not in ['A', 'G']:
            result[r][c] = '*'

    print("\nGrid with selected path:")

    for row in result:
        print(" ".join(row))

# RUN ALL SCENARIOS
for name, grid in scenarios.items():

    start, goal = find_positions(grid)

    print("\n\nSCENARIO:", name)

    # Reactive agent
    path1, trace1 = reactive_agent(grid, start, goal)

    display_results(
        name, grid,
        "RULE-BASED REACTIVE AGENT",
        path1, trace1
    )

    # Deliberative agent
    path2, trace2 = deliberative_agent(grid, start, goal)

    display_results(
        name, grid,
        "DELIBERATIVE AGENT",
        path2, trace2
    )

    print("\nCOMPARISON:")

    if path1 is not None:
        print("Reactive moves:", len(path1) - 1)
    else:
        print("Reactive agent failed.")

    if path2 is not None:
        print("Deliberative moves:", len(path2) - 1)
    else:
        print("Deliberative agent failed.")