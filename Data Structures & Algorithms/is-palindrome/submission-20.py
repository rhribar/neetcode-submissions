import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        left = 0
        right = len(s) - 1
            
        while left < right:
            if not self.check_if_alnum(s[left]):
                left += 1
                continue
            if not self.check_if_alnum(s[right]):
                right -= 1
                continue

            current_char = s[left].lower()
            mirrored_char = s[right].lower()

            if current_char != mirrored_char:
                return False

            left += 1
            right -= 1

        return True

    ''' def check_if_alnum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')) '''

    '''  def check_if_alnum(self, character: str) -> bool:
        code = ord(character)

        return (
            65 <= code <= 90      # A-Z
            or 97 <= code <= 122  # a-z
            or 48 <= code <= 57   # 0-9
        ) '''

    def check_if_alnum(self, character: str) -> bool:
        return re.fullmatch(r"[A-Za-z0-9]", character) is not None
