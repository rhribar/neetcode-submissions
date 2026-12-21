class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagram_dict = dict()

        for s in strs:
            freq_map = [0] * 26

            for char in s:
                index = ord(char) - ord("a")
                freq_map[index] += 1

            key = tuple(freq_map)

            if key not in anagram_dict:
                anagram_dict[key] = []

            anagram_dict[key].append(s)

        return list(anagram_dict.values())


