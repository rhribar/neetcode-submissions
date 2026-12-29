class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        waiting = []
        next_greater = {}

        for num in nums2:
            while waiting and num > waiting[-1]:
                smaller_number = waiting.pop()
                next_greater[smaller_number] = num

            waiting.append(num)
        
        res = []

        for num in nums1:
            res.append(next_greater.get(num, -1))

        return res