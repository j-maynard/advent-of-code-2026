import sys
sys.path.append('src')

import unittest
from day01 import readFile, findThreeCommonIds, multiplyResult

file = "test/test-input.txt"
badFile = "nofile.txt"
testList = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
expectedCommonIDList = [76, 57, 43]
expectedProdResult = 186276

class TestDay01(unittest.TestCase):
    def test_getInputOpensFile(self):
        result = readFile(file)
        self.assertIsNotNone(result)
        self.assertEqual(result, testList)

    def test_findThreeCommonIds(self):
        self.assertEqual(findThreeCommonIds(testList), expectedCommonIDList)

    def test_multiplyResult(self):
        self.assertEqual(multiplyResult(expectedCommonIDList), expectedProdResult)

if __name__ == "__main__":
    unittest.main()
