def getAction(self, gameState: GameState):
    def minimax(state, depth, agentIndex):
        if state.isWin() or state.isLose() or depth == self.depth:
            return self.evaluationFunction(state)
        
        if agentIndex == 0:
            return max(
                minimax(state.generateSuccessor(agentIndex, action), depth, 1)
                for action in state.getLegalActions(agentIndex)
            )
        else:
            
            nextAgent = agentIndex + 1
            if nextAgent == state.getNumAgents():
                nextAgent = 0
                depth += 1
            return min(
                minimax(state.generateSuccessor(agentIndex, action), depth, nextAgent)
                for action in state.getLegalActions(agentIndex)
            )
    bestAction = None
    bestScore = float("-inf")

    for action in gameState.getLegalActions(0):  
        successorState = gameState.generateSuccessor(0, action)
        score = minimax(successorState, 0, 1)  
        if score > bestScore:
            bestScore = score
            bestAction = action
    return bestAction
