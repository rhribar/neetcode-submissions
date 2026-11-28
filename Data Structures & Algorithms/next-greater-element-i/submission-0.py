class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        waiting = []
        next_greater = {}

        for number in nums2:
            while waiting and number > waiting[-1]:
                smaller_number = waiting.pop()
                next_greater[smaller_number] = number

            waiting.append(number)

        result = []

        for number in nums1:
            result.append(next_greater.get(number, -1))

        return result