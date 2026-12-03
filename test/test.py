from sys import path
path.append('src')

import unittest
from common import readFile, multiplyResult
from day01 import day1, findTopThreeCommonIds
from day02 import day2, findThreeLeastCommonIds
from day03 import gridFinder

file = "test/test-input.txt"
badFile = "nofile.txt"
testList = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
expectedTopCommonIDList = [76, 57, 43]
expectedBottomCommonIdList = [45, 55, 78]
expectedTopProdResult = 186276
expectBottomProdResult = 193050
smallGrid = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#"
]
smallGridHard = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#"
]
mediumGrid = [
    "#...#..",
    ".......",
    "..#...#",
    ".......",
    "#...#..",
    ".......",
    "..#...#"
]
hardGrid = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#"
]

fullGrid = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####"
]

class ModuleTest(unittest.TestCase):
    def test_getInputOpensFile(self):
        result = readFile(file)
        self.assertIsNotNone(result)
        self.assertEqual(result, testList)

    def test_findTopThreeCommonIds(self):
        self.assertEqual(findTopThreeCommonIds(testList), expectedTopCommonIDList)

    def test_expectedBottomCommonIdList(self):
        self.assertEqual(findThreeLeastCommonIds(testList), expectedBottomCommonIdList)

    def test_multiplyResult(self):
        self.assertEqual(multiplyResult(expectedTopCommonIDList), expectedTopProdResult)

    def test_smallGrid(self):
        self.assertEqual(gridFinder(smallGrid), 1)

    def test_smallGridHard(self):
        self.assertEqual(gridFinder(smallGridHard), 1)

    def test_mediumGrid(self):
        self.assertEqual(gridFinder(mediumGrid), 2)

    def test_hardGrid(self):
        self.assertEqual(gridFinder(hardGrid), 5)

    def test_fullGrid(self):
        self.assertEqual(gridFinder(fullGrid), 30)

class RunTest(unittest.TestCase):
    def test_day1(self):
        self.assertEqual(day1(testList), expectedTopProdResult)
    def test_day2(self):
        self.assertEqual(day2(testList), expectBottomProdResult)

if __name__ == "__main__":
    unittest.main()
