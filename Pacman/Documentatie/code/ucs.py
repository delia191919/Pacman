    while not priority.isEmpty():
        state, actions, cost = priority.pop()

        if problem.isGoalState(state):
            return actions

        if state not in visited:
            visited.add(state)
            for successor, action, step_cost in problem.getSuccessors(state):
                if successor not in visited:
                   priority.push((successor, actions + [action], cost + step_cost), cost + step_cost)
    return []