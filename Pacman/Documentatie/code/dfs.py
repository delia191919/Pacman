while not stack.isEmpty():
    state, actions = stack.pop()

    if problem.isGoalState(state):
        return actions

    if state not in visited:
        visited.add(state)
        for successor, action, cost in problem.getSuccessors(state):
            if successor not in visited:
                stack.push((successor, actions + [action]))
