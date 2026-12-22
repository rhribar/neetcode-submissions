class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        left = 0

        countS1 = [0] * 26
        countS2Wind = [0] * 26

        res = []

        for char in p:
            countS1[ord(char)-ord("a")] += 1

        for right in range(len(s)):
            countS2Wind[ord(s[right])-ord("a")] += 1

            if right - left + 1 > len(p):
                countS2Wind[ord(s[left])-ord("a")] -= 1
                left += 1

            if right - left + 1 == len(p):
                if countS1 == countS2Wind:
                    res.append(left)

        return res
