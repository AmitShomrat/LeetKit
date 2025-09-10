from interfaces.problem_interface import ProblemInterface
from .solution import Solution

class PalindromNumberAdapter(ProblemInterface):

    def __init__(self):
        self.solver = Solution()

    def solve (self, x: int):
        return self.solver.is_pal(x)