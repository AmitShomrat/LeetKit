class Solution():
    def removeDuplicates(self, nums: list[int]) -> int:
        """
            LeetCode Level: Easy.
            Given list on integers in Non-decending order return the k unique values and remove the duplicate in-place suche that
            each unique element appears only once.
        """
        mapping = {}
        newList = []
        for num in nums:
            if num in mapping: # Already been seen.
                mapping[num] = mapping[num] + 1 # Accumlator.
            else: # First appearence.
                newList.append(num) 
                mapping[num] = 1 

        nums.clear()
        nums.extend(newList)        
        return len(nums) # K unique elements.is to the m