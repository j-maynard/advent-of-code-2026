import sys
sys.path.append('src')

import unittest
from day02 import readFile, findTopThreeCommonIds, findThreeLeastCommonIds, multiplyResult

file = "test/test-input.txt"
badFile = "nofile.txt"
testList = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
expectedTopCommonIDList = [76, 57, 43]
expectedBottomCommonIdList = [45, 55, 78]
expectedTopProdResult = 186276
expectBottomProdResult = 193050

class TestDay01(unittest.TestCase):
    def test_getInputOpensFile(self):
        result = readFile(file)
        self.assertIsNotNone(result)
        self.assertEqual(result, testList)

    def test_findThreeCommonIds(self):
        self.assertEqual(findTopThreeCommonIds(testList), expectedTopCommonIDList)

    def test_findThreeLeastCommonIds(self):
        self.assertEqual(findThreeLeastCommonIds(testList), expectedBottomCommonIdList)

    def test_multiplyResult(self):
        self.assertEqual(multiplyResult(expectedTopCommonIDList), expectedTopProdResult)
        self.assertEqual(multiplyResult(expectedBottomCommonIdList), expectBottomProdResult)

if __name__ == "__main__":
    unittest.main()
