from sys import path
path.append('src')

import unittest
from common import readIdFile, readMapFile, multiplyResult
from day01 import day1, findTopThreeCommonIds
from day02 import day2, findThreeLeastCommonIds
from day03 import day3, buildGrid, gridSize

idTestFile = "test/id-test-input.txt"
mapTestFile = "test/map-test-input.txt"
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
smallGridResult = 1
smallGridHard = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#"
]
smallGridHardResult = 1
mediumGrid = [
    "#...#..",
    ".......",
    "..#...#",
    ".......",
    "#...#..",
    ".......",
    "..#...#"
]
mediumGridResult = 2
hardGrid = [
    "#.#.#",
    ".....",
    "#.#.#",
    ".....",
    "#.#.#"
]
hardGridResult = 5
fullGrid = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####"
]
fullGridResult = 30

class ModuleTest(unittest.TestCase):
    def test_getIdInputOpensFile(self):
        result = readIdFile(idTestFile)
        self.assertIsNotNone(result)
        self.assertEqual(result, testList)

    def test_getMapInputOpensFile(self):
        result = readMapFile(mapTestFile)
        self.assertIsNotNone(result)
        self.assertEqual(result, hardGrid)

    def test_findTopThreeCommonIds(self):
        self.assertEqual(findTopThreeCommonIds(testList), expectedTopCommonIDList)

    def test_expectedBottomCommonIdList(self):
        self.assertEqual(findThreeLeastCommonIds(testList), expectedBottomCommonIdList)

    def test_multiplyResult(self):
        self.assertEqual(multiplyResult(expectedTopCommonIDList), expectedTopProdResult)

    def test_smallGrid(self):
        grid = buildGrid(smallGrid)
        expectedGrid = [
            {
                "topLeft": {"x": 0, "y": 0},
                "topRight": {"x": 4, "y": 0},
                "bottomLeft": {"x": 0, "y": 4},
                "bottomRight": {"x": 4, "y": 4}
            }
        ]
        self.assertEqual(grid, expectedGrid)
        self.assertEqual(gridSize(smallGrid), smallGridResult)

    def test_smallGridHard(self):
        expectedGrid = [{'topLeft': {'y': 1, 'x': 1}, 'topRight': {'y': 1, 'x': 4}, 'bottomLeft': {'y': 4, 'x': 1}, 'bottomRight': {'y': 4, 'x': 4}}]
        grid = buildGrid(smallGridHard)
        self.assertEqual(grid, expectedGrid)
        self.assertEqual(gridSize(smallGridHard), smallGridHardResult)

    def test_mediumGrid(self):
        grid = buildGrid(mediumGrid)
        expectedGrid = [{'topLeft': {'y': 0, 'x': 0}, 'topRight': {'y': 0, 'x': 4}, 'bottomLeft': {'y': 4, 'x': 0}, 'bottomRight': {'y': 4, 'x': 4}}, {'topLeft': {'y': 2, 'x': 2}, 'topRight': {'y': 2, 'x': 6}, 'bottomLeft': {'y': 6, 'x': 2}, 'bottomRight': {'y': 6, 'x': 6}}]
        self.assertEqual(grid, expectedGrid)
        self.assertEqual(gridSize(mediumGrid), mediumGridResult)

    def test_hardGrid(self):
        self.assertEqual(gridSize(hardGrid), hardGridResult)

    def test_fullGrid(self):
        self.assertEqual(gridSize(fullGrid), fullGridResult)

class RunTest(unittest.TestCase):
    def test_day1(self):
        self.assertEqual(day1(idTestFile), expectedTopProdResult)
    def test_day2(self):
        self.assertEqual(day2(idTestFile), expectBottomProdResult)
    def test_day3(self):
        self.assertEqual(day3(mapTestFile), hardGridResult)

if __name__ == "__main__":
    unittest.main()
