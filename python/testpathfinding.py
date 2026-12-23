from pathfinding import bfs

def test_valid_path():
    grid = [
        [0, 1, 0],
        [0, 1, 0],
        [0, 0, 0]
    ]

    start = (0, 0)
    goal = (0, 2)

    path = bfs(grid, start, goal)

    expected_path = [
        (0, 0), (1, 0), (2, 0),
        (2, 1), (2, 2), (1, 2), (0, 2)
    ]

    assert path == expected_path


def test_unreachable_goal():
    grid = [
        [0, 1, 0],
        [0, 1, 0],
        [0, 1, 0]
    ]

    start = (0, 0)
    goal = (0, 2)

    path = bfs(grid, start, goal)

    assert path == []


test_valid_path()
test_unreachable_goal()

print("All tests passed!")