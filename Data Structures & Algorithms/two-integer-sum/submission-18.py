class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        
        for i in range(len(nums)):
            current = nums[i]

            needed = target - current

            if needed in seen:                
                needed_index = seen[needed]
                return [needed_index, i]

            seen[current] = i



        print(seen, target)


        pass    

        

        
