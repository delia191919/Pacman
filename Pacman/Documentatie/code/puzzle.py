def manhattan_distance(state):
    puzzle = state.puzzle
    goal_positions = {1: (0, 1), 2: (0, 2), 3: (1, 0),
                      4: (1, 1), 5: (1, 2), 6: (2, 0),
                      7: (2, 1), 8: (2, 2), 0: (0, 0)}

    distance = 0
    for index, value in enumerate(puzzle):
        if value != 0:
            x1, y1 = index // 3, index % 3
            x2, y2 = goal_positions[value]
            distance += abs(x1 - x2) + abs(y1 - y2)
    return distance