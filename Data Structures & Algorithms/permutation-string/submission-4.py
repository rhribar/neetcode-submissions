class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freqS1 = [0] * 26
        freqS2Window = [0] * 26

        for char in s1:
            freqS1[ord(char) - ord('a')] += 1

        lenS1 = len(s1)
        left = 0

        for right in range(len(s2)):
            freqS2Window[ord(s2[right]) - ord('a')] += 1

            if right - left + 1 > lenS1:
                freqS2Window[ord(s2[left]) - ord('a')] -= 1
                left += 1

            if right - left + 1 == lenS1:
                if freqS1 == freqS2Window:
                    return True
        
        return False
