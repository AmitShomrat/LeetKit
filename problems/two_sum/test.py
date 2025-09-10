import unittest
from .adapter import TwoSumAdapter

class TestTwoSum(unittest.TestCase): # Inherit test module for asserts methods.
    def setUp(self):
        self.problem = TwoSumAdapter() # The Test class holds adapter instance.

    def test_case_1(self):
        self.assertEqual(self.problem.solve([4, 9, 6, 10], 13), [0, 1])

    def test_case_2(self):
        self.assertEqual(self.problem.solve([8, 7, 11, 2], 10), [0, 3]) 