class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # lets use a dict here

        count_dict = {}

        for num in nums:
            count_dict[num] = count_dict.get(num, 0) + 1

        result = []

        i = 0

        sorted_counts = dict(sorted(count_dict.items(), key=lambda item: item[1], reverse=True))

        for key, count in sorted_counts.items():
            
            if k > i:
                result.append(key)

            i += 1

        return result
