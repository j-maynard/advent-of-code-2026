#!/usr/bin/env python3
from sys import argv, exit, path
path.append('src')
from day01 import readFile, findThreeCommonIds, multiplyResult

def main():
    if argv[1] is None:
        print('Must supply an input file to run')
        exit(1)
    idList = readFile(argv[1])
    mostCommonIds = findThreeCommonIds(idList)
    result = multiplyResult(mostCommonIds)
    print(result)

if __name__ == "__main__":
    main()
