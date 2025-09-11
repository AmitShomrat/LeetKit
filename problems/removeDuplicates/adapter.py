from interfaces.problem_interface import ProblemInterface
from .solution import Solution

class removeDuplicatesAdapter(ProblemInterface):
    def __init__ (self):
        self.solver = Solution()

    def solve (self, nums: list[int]) -> int:
        return self.solver.removeDuplicates(nums)