class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        parsed_string: str = ""

        for character in s:
            if character.isalnum():
                parsed_string += character.lower()
            
        for i in range(len(parsed_string) // 2):
            current_str = parsed_string[i]
            mirrored_str = parsed_string[len(parsed_string) - 1 - i]

            if current_str != mirrored_str:
                return False

        return True