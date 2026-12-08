class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        word_set = set(wordDict)

        n = len(s)

        can_reach = [False] * (n + 1)

        can_reach[0] = True

        for start in range(n):
            if can_reach[start] is False:
                continue

            for end in range(start + 1, n + 1):
                if s[start:end] in word_set:
                    can_reach[end] = True

        return can_reach[-1]
