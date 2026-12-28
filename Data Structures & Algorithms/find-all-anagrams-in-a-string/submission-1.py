class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        freqS = [0] * 26
        freqP = [0] * 26

        left = 0

        lenP = len(p)
        res = []

        for char in p:
            freqP[ord(char) - ord('a')] += 1

        for right in range(len(s)):
            freqS[ord(s[right]) - ord('a')] += 1

            if right - left + 1 > lenP:
                freqS[ord(s[left]) - ord('a')] -= 1

                left += 1

            if right - left + 1 == lenP:
                if freqS == freqP:
                    res.append(left)

        return res
