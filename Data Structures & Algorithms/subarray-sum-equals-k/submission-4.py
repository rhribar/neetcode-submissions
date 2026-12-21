class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        # i will store running sum into the dict

        prefix_sum = {0: 1}
        running_sum = 0
        res = 0

        for num in nums:
            running_sum += num
            needed = running_sum - k

            if needed in prefix_sum:
                res += prefix_sum[needed]

            prefix_sum[running_sum] = (
                prefix_sum.get(running_sum, 0) + 1
            )

        return res
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        """ prefix_counts = {0: 1} # counter for how many times it has occured
        current_sum = 0
        result = 0

        for num in nums:
            current_sum += num

            needed_prefix = current_sum - k
            result += prefix_counts.get(needed_prefix, 0)

            prefix_counts[current_sum] = (
                prefix_counts.get(current_sum, 0) + 1
            )

        return result"""