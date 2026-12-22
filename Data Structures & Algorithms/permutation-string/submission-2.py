class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        countS1 = [0] * 26
        countS2Wind = [0] * 26

        for char in s1:
            countS1[ord(char)-ord("a")] += 1
        
        for right in range(len(s2)):
            countS2Wind[ord(s2[right])-ord("a")] += 1

            if right - left + 1 > len(s1):
                countS2Wind[ord(s2[left])-ord("a")] -= 1
                left += 1

            if right - left + 1 == len(s1):
                if countS1 == countS2Wind:
                    return True
            
        return False
