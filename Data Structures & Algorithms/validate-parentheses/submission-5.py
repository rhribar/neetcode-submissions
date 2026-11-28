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

        isMatch = False

        for i in range(len(s)):

            closing_bracket = closing_to_opening_brackets.get(s[i])
            is_closing_bracket = closing_bracket is not None
            print(is_closing_bracket)

            if not is_closing_bracket:
                stack.append(s[i])
                print("append", s[i])
            else:
                if not stack:
                    return False
                print("prinotu", stack[-1], closing_bracket)
                isMatch = stack[-1] == closing_bracket
                if isMatch:
                    stack.pop()
                else:
                    return False

        return not stack
