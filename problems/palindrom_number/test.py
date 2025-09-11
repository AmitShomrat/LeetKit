import unittest
from .adapter import PalindromNumberAdapter
class TestPalindromNumber(unittest.TestCase):
    def setUp(self):
        self.problem = PalindromNumberAdapter()
    def test_positive_even_palindrom(self):
        self.assertTrue(self.problem.solve(1221))

    def test_positive_odd_palindrom(self):
        self.assertTrue(self.problem.solve(121))

    def test_negetive_palindrom(self):
        self.assertFalse(self.problem.solve(-121))    

    def test_zero(self):
        self.assertTrue(self.problem.solve(0))

    def test_single_digit(self):
        self.assertTrue(self.problem.solve(7))      
        
    def test_non_palindrom(self):
        self.assertFalse(self.problem.solve(124))     