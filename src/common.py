from math import prod
from sys import exit

def readFile(path):
    try:
        with open(path) as f:
            return  [int(line.rstrip()) for line in f]
    except:
        print("\nFailed to open file: ", path)
        exit(1)

def multiplyResult(returnList):
    result = prod(returnList)
    return result
