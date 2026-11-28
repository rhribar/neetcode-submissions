class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        right_nums1 = m - 1 # full
        right_nums2 = n - 1
        write_pointer = len(nums1) - 1

        while right_nums2 >= 0:
            if right_nums1 >= 0 and nums1[right_nums1] > nums2[right_nums2]:
                nums1[write_pointer] = nums1[right_nums1]
                right_nums1 -= 1
            else:
                nums1[write_pointer] = nums2[right_nums2]
                right_nums2 -= 1

            write_pointer -= 1

        return None
