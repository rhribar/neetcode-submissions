class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return nums
        mid = int(len(nums) // 2)
        left = self.sortArray(nums[mid:])
        right = self.sortArray(nums[:mid])

        return self.merge(left, right)

    def merge(self, nums1: List[int], nums2: List[int]):
        combined = []
        i = 0
        j = 0

        while len(nums1) > i and len(nums2) > j:
            if nums1[i] < nums2[j]:
                combined.append(nums1[i])
                i += 1
            else:
                combined.append(nums2[j])
                j += 1
        
        while len(nums1) > i:
            combined.append(nums1[i])
            i += 1

        while len(nums2) > j:
            combined.append(nums2[j])
            j += 1
        
        return combined
