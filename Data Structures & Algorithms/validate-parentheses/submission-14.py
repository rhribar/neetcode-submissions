class Solution:
    def isValid(self, s: str) -> bool:

        if len(s) < 2:
            return False

        matching_bracket = {
            "]": "[",
            ")": "(",
            "}": "{"
        }

        stack = []

        for char in s:
            if char in matching_bracket:
                if len(stack) == 0:
                    return False

                last_element = stack.pop()
                if matching_bracket[char] != last_element:
                    return False
            else:
                stack.append(char)

        if len(stack) != 0:
            return False
        else:
            return True

        """left = 0
        right = len(s) - 1

        # push on a stack, if opening, and then pop if closing

        while left < right:
            if s[left] != matching_bracket[s[right]]:
                return False

            left += 1
            right -= 1

        return True"""

        



