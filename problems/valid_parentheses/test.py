import unittest
from .adapter import ValidParenthesesAdapter

class TestValidParentheses(unittest.TestCase):
    def setUp(self):
        self.problem = ValidParenthesesAdapter()
    
    def test_valid_1(self):
        self.assertTrue(self.problem.solve('{([])}'))
    
    def test_valid_2(self):
        self.assertTrue(self.problem.solve('{}()[]'))
    
    def test_valid_3(self):
        self.assertTrue(self.problem.solve('()'))
    
    def test_valid_4(self):
        self.assertTrue(self.problem.solve(''))

    def test_invalid_1(self):
        self.assertFalse(self.problem.solve('{(})'))
        
    def test_invalid_2(self):
        self.assertFalse(self.problem.solve('(}'))
        
    def test_invalid_3(self):
        self.assertFalse(self.problem.solve('([)]'))
        
    def test_invalid_4(self):
        self.assertFalse(self.problem.solve('('))            