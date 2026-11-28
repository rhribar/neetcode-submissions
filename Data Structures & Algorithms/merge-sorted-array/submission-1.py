class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        # go backwards, add bigger to the right, go up to nums2 exhaustion, but be careful on the boundary case for nums1

        right_index_1 = m - 1
        right_index_2 = n - 1
        write_pointer = len(nums1) - 1

        while right_index_2 >= 0:
            if nums2[right_index_2] < nums1[right_index_1] and right_index_1 >= 0:
                nums1[write_pointer] = nums1[right_index_1]
                right_index_1 -= 1
            else:
                nums1[write_pointer] = nums2[right_index_2]
                right_index_2 -= 1

            write_pointer -= 1

        