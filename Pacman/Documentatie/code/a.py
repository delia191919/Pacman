    while not priority.isEmpty():
        state, actions, cost = priority.pop()

        if problem.isGoalState(state):
            return actions

        if state not in visited or cost < visited[state]:
            visited[state] = cost
            for successor, action, step_cost in problem.getSuccessors(state):
                new_cost = cost + step_cost
                priority.push((successor, actions + [action], new_cost),
                              new_cost + heuristic(successor, problem))