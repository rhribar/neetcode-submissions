class Solution:
    def isValid(self, s: str) -> bool:

        if len(s) < 2:
            return False
        
        matching_brackets = {
            "]": "[",
            "}": "{",
            ")": "("
        }

        temp = []

        for char in s:
            if char in matching_brackets:
                if len(temp) == 0:
                    return False

                last_el = temp.pop()

                if last_el != matching_brackets[char]:
                    return False
            else:
                temp.append(char)

        return len(temp) == 0