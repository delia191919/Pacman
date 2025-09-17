for action in [Directions.NORTH, Directions.SOUTH, Directions.EAST, Directions.WEST]:
    x, y = currentPosition
    dx, dy = Actions.directionToVector(action)
    nextx, nexty = int(x + dx), int(y + dy)
    if not walls[nextx][nexty]:
        nextPosition = (nextx, nexty)
        visitedCorners = list(remainingCorners)
        if nextPosition in visitedCorners:
            visitedCorners.remove(nextPosition)
        successors.append(((nextPosition, tuple(visitedCorners)), action, 1))
