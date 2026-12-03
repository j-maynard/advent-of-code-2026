from common import multiplyResult

def findTopThreeCommonIds(idList):
    top3 = []
    idDict = {}
    for id in idList:
        if id in idDict:
           idDict[id] = idDict[id] + 1
        else:
            idDict[id] = 1
    for i in range(3):
        item = max(idDict.values())
        for id, value in idDict.items():
            if value == item:
                top3.append(id)
                idDict.pop(id)
                break
    top3.sort(reverse=True)
    return top3

def day1(idList):
    print("Running Day 1\n")
    mostCommonIds = findTopThreeCommonIds(idList)
    result = multiplyResult(mostCommonIds)
    return result
