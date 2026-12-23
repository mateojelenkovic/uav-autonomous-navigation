from generate_maps import create_map
from pathfinding import bfs
from visualize import visualize_map


grid, start, goal = create_map()

path = bfs(grid, start, goal)

if path:
    print("Final path:", path)
else:
    print("No path found!")

visualize_map(grid, start, goal, path)