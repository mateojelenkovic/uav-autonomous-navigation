import matplotlib.pyplot as plt


def visualize_map(grid, start, goal, path):

    plt.imshow(grid, cmap="Greys", vmin=0, vmax=1)

    plt.scatter(start[1], start[0], color="green",
                s=200, label="Start")

    plt.scatter(goal[1], goal[0], color="blue",
                s=200, label="Goal")

    if path:
        path_rows = []
        path_cols = []

        for row, col in path:
            path_rows.append(row)
            path_cols.append(col)

        plt.plot(path_cols, path_rows, color="red",
                 linewidth=3, label="Path")

    plt.title("UAV Navigation Environment")
    plt.legend()
    plt.show()