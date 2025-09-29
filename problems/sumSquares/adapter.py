from interfaces.problem_interface import ProblemInterface
from problems.sumSquares.solution import Solution

class SumSquarsAdapter(ProblemInterface):
    def __init__ (self):
        self.solver = Solution()

    def solve (self, nums: list[int]):
        return self.solver.sumSquares(nums)
        