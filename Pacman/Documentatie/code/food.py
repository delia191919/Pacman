position, foodGrid = state
    unvisitedFoods = foodGrid.asList()

    if not unvisitedFoods:
        return 0

    nearestDistance = min(util.manhattanDistance(position, food) for food in unvisitedFoods)

    maxFoodsDistance = max(util.manhattanDistance(food1, food2) for food1 in unvisitedFoods for food2 in unvisitedFoods)

    if(len(unvisitedFoods) == 1):
        return nearestDistance
    else:
        return nearestDistance + maxFoodsDistance