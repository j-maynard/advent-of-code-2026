from sys import path
path.append('src')

import unittest
from common import readFile, multiplyResult
from day01 import day1, findTopThreeCommonIds
from day02 import day2, findThreeLeastCommonIds

file = "test/test-input.txt"
badFile = "nofile.txt"
testList = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
expectedTopCommonIDList = [76, 57, 43]
expectedBottomCommonIdList = [45, 55, 78]
expectedTopProdResult = 186276
expectBottomProdResult = 193050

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

class RunTest(unittest.TestCase):
    def test_day1(self):
        self.assertEqual(day1(testList), expectedTopProdResult)
    def test_day2(self):
        self.assertEqual(day2(testList), expectBottomProdResult)

if __name__ == "__main__":
    unittest.main()
