class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq_map = dict()

        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1

        num_to_freq = []

        for num, freq in freq_map.items():
            num_to_freq.append((freq, num))

        res = []

        num_to_freq.sort(reverse=True)

        for freq, num in num_to_freq[0:k]:
            res.append(num)

        return res
