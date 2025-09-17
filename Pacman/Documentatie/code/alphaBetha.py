def getAction(self, gameState: GameState):
    def alphaBeta(state, depth, agentIndex, alpha, beta):
        if state.isWin() or state.isLose() or depth == self.depth:
            return self.evaluationFunction(state)

        if agentIndex == 0: 
            value = float("-inf")
            for action in state.getLegalActions(agentIndex):
                successorState = state.generateSuccessor(agentIndex, action)
                value = max(value, alphaBeta(successorState, depth, 1, alpha, beta))
                if value > beta: 
                    return value
                alpha = max(alpha, value)  
            return value
        else:  
            value = float("inf")
            nextAgent = agentIndex + 1
            if nextAgent == state.getNumAgents(): 
                nextAgent = 0
                depth += 1
            for action in state.getLegalActions(agentIndex):
                successorState = state.generateSuccessor(agentIndex, action)
                value = min(value, alphaBeta(successorState, depth, nextAgent, alpha, beta))
                if value < alpha:
                    return value
                beta = min(beta, value) 
            return value

    alpha = float("-inf")
    beta = float("inf")
    bestAction = None
    bestScore = float("-inf")

    for action in gameState.getLegalActions(0):  
        successorState = gameState.generateSuccessor(0, action)
        score = alphaBeta(successorState, 0, 1, alpha, beta)
        if score > bestScore:
            bestScore = score
            bestAction = action
        alpha = max(alpha, bestScore)  

    return bestAction
