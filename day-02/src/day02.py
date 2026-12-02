# Input https://adventofcode.com/2026/day/1/input
from math import prod
from sys import exit
import urllib.request as request

def readFile(path):
    try:
        with open(path) as f:
            return  [int(line.rstrip()) for line in f]
    except:
        print("\nFailed to open file: ", path)
        exit(1)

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

def multiplyResult(returnList):
    result = prod(returnList)
    return result
