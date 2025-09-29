class Solution:
    """
        given anny list of numbers return the sum of squares.
        Input: list of integers
        Output: integer
        PreCondition:
        PostCondition: 
    """     
    def sumSquares(self, nums: list[int]) -> int:
        sum = 0
        for num in nums: 
            sum += num*num

        return sum    