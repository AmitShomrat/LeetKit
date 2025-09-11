# Tests must have signature of the format def test_*
import unittest
from .adapter import removeDuplicatesAdapter
class TestRemoveDuplicates(unittest.TestCase):
    def setUp(self) -> None:
        self.problem = removeDuplicatesAdapter()
    def test_case_1(self):
        nums = [1,1,1,3,4,6,8]
        k = self.problem.solve(nums)
        self.assertEqual(k,5)
        self.assertEqual(nums,[1,3,4,6,8])    