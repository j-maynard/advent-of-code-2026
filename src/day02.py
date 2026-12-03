from common import readIdFile, multiplyResult

def findThreeLeastCommonIds(idList):
    bottom3 = []
    idDict = {}
    for id in idList:
        if id in idDict:
           idDict[id] = idDict[id] + 1
        else:
            idDict[id] = 1
    for i in range(3):
        item = min(idDict.values())
        for id, value in idDict.items():
            if value == item:
                bottom3.append(id)
                idDict.pop(id)
                break
    bottom3.sort()
    return bottom3

def day2(inputFile):
    print("Running Day 2\n")
    idList = readIdFile(inputFile)
    mostCommonIds = findThreeLeastCommonIds(idList)
    result = multiplyResult(mostCommonIds)
    return result
