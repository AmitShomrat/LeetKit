class Solution:
    def is_pal (self, x: int) -> bool:
        """
            LeetCode Level: Easy.
            Given Interger return whether the number is palindrom or not ( Do not use str conversions ).
        """
        # Negative numbers and numbers ending with 0 (but not 0 itself) can't be palindrome
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0
        while x > reversed_half: # 1221 > 0 -> r = 0 * 10 + 1221 % 10 = 1, x = 122; 122 > 1 -> r = 1 * 10 + 122 % 10 = 12, x = 12; (Done when x = r for even num or x < r )
            reversed_half = reversed_half * 10 + x % 10
            x = x // 10

        # For even length: x == reversed_half
        # For odd length: x == reversed_half // 10
        return x == reversed_half or x == reversed_half // 10 # 12 == 12 for 1221 & 1 = 12 % 10 for 121 