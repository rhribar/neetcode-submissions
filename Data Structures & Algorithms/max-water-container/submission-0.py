class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1
        max_area = 0 # dont forget min(two pointer (heights)) * index diff

        while left < right:
            
            min_height = min(heights[left], heights[right])
            len_index = right - left

            area = min_height * len_index
            max_area = max(max_area, area)

            if heights[right] >= heights[left]:
                left += 1
            else:
                right -= 1

            """if heights[right] < heights[right - 1]:
                right -= 1
            elif heights[left] < heights[left + 1]:
                left += 1"""


        return max_area
            
