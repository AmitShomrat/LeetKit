from interfaces.problem_interface import ProblemInterface
from .solution import Solution

class TwoSumAdapter(ProblemInterface):
    def __init__(self):
        self.solver = Solution()

    def solve(self, *args, **kwargs):
        return self.solver.twoSum(*args, **kwargs)

    