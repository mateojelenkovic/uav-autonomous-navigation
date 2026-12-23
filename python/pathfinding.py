
def bfs(grid, start, goal):

    # Setting the directions for movement (up, down, left, right)
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    # Initialize the frontier with the start position and a set to keep track of reached position
    frontier = [start]
    reached = {start}
    came_from = {start: None}


    # Exploring the grid using a simple breadth-first search algorithm
    while frontier:
        current = frontier.pop(0)

        if current == goal:
            break

        for dr, dc in directions:
            new_row = current[0] + dr
            new_col = current[1] + dc

            if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[0]):
                next_pos = (new_row, new_col)

                if grid[new_row][new_col] == 0 and next_pos not in reached:
                    frontier.append(next_pos)
                    reached.add(next_pos)
                    came_from[next_pos] = current


    # Reconstruct the path from start to goal, checking if the goal is reachable or not as well
    path = []

    if goal in came_from:
        current = goal

        while current is not None:
            path.append(current)
            current = came_from[current]

        path.reverse()

    return path
