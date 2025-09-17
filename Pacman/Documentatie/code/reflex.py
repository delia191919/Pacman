def evaluationFunction(self, currentGameState: GameState, action):
    successorGameState = currentGameState.generatePacmanSuccessor(action)
    newPos = successorGameState.getPacmanPosition()
    newFood = successorGameState.getFood()
    newGhostStates = successorGameState.getGhostStates()
    newScaredTimes = [ghostState.scaredTimer for ghostState in newGhostStates]

    foodPosition = newFood.asList()
    foodDistances = [manhattanDistance(newPos, food) for food in foodPosition]

    closestFood = min(foodDistances) if foodDistances else 1

    distanceToGhosts = []
    for ghostState in newGhostStates:
        ghostPosition = ghostState.getPosition()
        distanceToGhosts.append(manhattanDistance(newPos, ghostPosition))

    closestGhost = min(distanceToGhosts)
    if closestGhost == 0:
        closestGhost = 1

    foodFactor = 1.0 / closestFood
    ghostPenalty = -2.0 / closestGhost

    return successorGameState.getScore() + foodFactor + ghostPenalty
