# Tests must have signature of the format def test_*
import unittest
from .adapter import SumSquarsAdapter
class TestsumSquares(unittest.TestCase):
    def setUp(self):
        self.problem = SumSquarsAdapter()
    def test_case1(self):
        self.assertEqual(self.problem.solve([1,2,3]), 14)
    def test_case2(self): 
        self.assertEqual(self.problem.solve([2,3,4]), 29)
