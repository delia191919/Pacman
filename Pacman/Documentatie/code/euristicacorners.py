nearestDistance = None
for corner in unvisitedCorners:
    distance = util.manhattanDistance(currentPosition, corner)
    if nearestDistance is None or distance < nearestDistance:
        nearestDistance = distance
 
farthestDistance = None
for corner in unvisitedCorners:
    distance = util.manhattanDistance(currentPosition, corner)
    if farthestDistance is None or distance > farthestDistance:
        farthestDistance = distance
