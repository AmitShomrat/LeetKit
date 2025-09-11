from interfaces.problem_interface import ProblemInterface
from .solution import Solution
class ValidParenthesesAdapter (ProblemInterface):
    def __init__(self):
        self.solver = Solution()
    
    def solve (self, exp: str): 
        return self.solver.is_valid_parentheses(exp)    