class Solution:
    
    def isValid(self, s: str) -> bool:

        stack = []

        closing_to_opening_brackets = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        if len(s) % 2 != 0:
            return False

        for i in range(len(s)):
            character = s[i]
            
            if character not in closing_to_opening_brackets:
                stack.append(character)
            else:
                expected_opening = closing_to_opening_brackets[character]

                if not stack:
                    return False
                
                if stack[-1] == expected_opening:
                    stack.pop()
                else:
                    return False
            
        return not stack
