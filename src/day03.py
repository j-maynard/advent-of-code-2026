from common import readMapFile

TREE = "#"

def findTopTrees(line, lineNumber, start):
    line = list(line)[start:]
    treeCordinates = None
    for idx, c in enumerate(line):
        if c == TREE:
            treeCordinates = {"y": lineNumber, "x": idx+start}
            break
    return treeCordinates

def findBottomTrees(line, lineNumber, start):
    lineList = list(line)
    treeCordinates = None
    if lineList[start] == TREE:
        treeCordinates = {"y": lineNumber, "x": start}
    return treeCordinates

# processed grid:
# [
#   {
#      topLeft: {x: 0 y: 0},
#      topRight: {x: 0 y: 0},
#      bottomLeft: {x: 0 y: 0},
#      bottomRight: {x: 0 y: 0}
#   }
# ]
def buildGrid(mapList):
    grid = []
    # For each line...
    for idx, line in enumerate(mapList):
        # Find the first tree on the line
        nextTreeStart = 0
        leftTree = findTopTrees(line, idx, nextTreeStart)
        while(leftTree):
            topLeftTree = leftTree
            nextLeftTreeStart = leftTree["x"] + 1
            rightTree = findTopTrees(line, idx, nextLeftTreeStart)
            while(rightTree):
                topRightTree = rightTree
                nextRightTreeStart = rightTree["x"] + 1
                gap = topRightTree["x"] - topLeftTree["x"]
                # If the gap between the top and bottom is bigger than the map
                # Stop here because you've reached the end
                y = idx + gap
                if y >= len(mapList): break
                bottomLeftTree = findBottomTrees(mapList[y], y, topLeftTree["x"])
                bottomRightTree = findBottomTrees(mapList[y], y, topRightTree["x"])
                if bottomLeftTree and bottomRightTree:
                    grid.append({
                        "topLeft": topLeftTree, "topRight": topRightTree, "bottomLeft": bottomLeftTree, "bottomRight": bottomRightTree
                    })
                if nextRightTreeStart >= len(line): break
                rightTree = findTopTrees(line, idx, nextRightTreeStart)
            if nextLeftTreeStart >= len(line): break
            leftTree = findTopTrees(line, idx, nextLeftTreeStart)
    return grid

def gridSize(mapList):
    grid = buildGrid(mapList)
    return len(grid)

def day3(inputFile):
    print("Running Day 3\n")
    mapList = readMapFile(inputFile)
    result = gridSize(mapList)
    return result
