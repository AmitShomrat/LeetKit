class Solution ():
    def is_valid_parentheses(self, exp: str) -> bool:
        f"""
            LeetCode Level: Easy.
            Given expression of string containing just characters '(' ')' '{' '}' '[' ']'
            Determine if the input string is valid if:
                1. Open brackets are closed by the same type of brackets.
                2. Open brackets are closed in the correct order.
                3. Every closing bracket has a matching opening one before it.
        """
        stack = []
        mapping = { '}': '{', ')': '(', ']': '[' }
        for char in exp:
            if char in mapping: # Closing Bracket.        
                if not stack or stack.pop() != mapping[char]: 
                    return False
            else:
                stack.append(char)
        if not stack:
            return True           

        return False