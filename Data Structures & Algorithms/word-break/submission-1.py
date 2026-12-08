class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        word_set = set(wordDict) 

        can_reach = [False] * (len(s) + 1)
        can_reach[0] = True

        for start in range(len(s)):
            if not can_reach[start]:
                continue

            for end in range(start + 1, len(s) + 1):
                candidate_word = s[start:end]

                if candidate_word in word_set:
                    can_reach[end] = True


        return can_reach[-1]

    