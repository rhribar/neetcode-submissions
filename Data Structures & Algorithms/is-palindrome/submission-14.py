class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        parsed_string: str = ""

        for character in s:
            if character.isalnum():
                parsed_string += character.lower()

        left = 0
        right = len(parsed_string) - 1
            
        while left < right:
            current_str = parsed_string[left]
            mirrored_str = parsed_string[right]

            print(current_str, mirrored_str)
            if current_str != mirrored_str:
                return False

            left += 1
            right -= 1

        return True