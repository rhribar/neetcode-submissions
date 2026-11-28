class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        left = 0
        right = len(s) - 1
            
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue

            current_str = s[left].lower()
            mirrored_str = s[right].lower()

            print(current_str, mirrored_str)
            if current_str != mirrored_str:
                return False

            left += 1
            right -= 1

        return True