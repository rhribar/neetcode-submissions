class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26
        left = 0
        max_frequency = 0
        result = 0

        for right in range(len(s)):
            index = ord(s[right]) - ord('A')
            count[index] += 1
            max_frequency = max(max_frequency, count[index])

            while (right - left + 1) - max_frequency > k:
                left_index = ord(s[left]) - ord('A')
                count[left_index] -= 1
                left += 1

            result = max(result, right - left + 1)
            
        return result


            
        

         