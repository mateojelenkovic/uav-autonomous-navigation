def create_map():
    # creating simple grid for UAV navigation
    grid = [
        [0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0]
    ]


    # Define the start and goal positions
    start = (0, 0)
    goal = (4, 4)

    return grid, start, goal


grid, start, goal = create_map()



