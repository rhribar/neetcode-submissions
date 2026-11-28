class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # empty boundary case

        anagram_dict = {}

        for string in strs:
            anagram_key = "".join(sorted(string))

            anagram_dict.setdefault(anagram_key, []).append(string)

        return list(anagram_dict.values())