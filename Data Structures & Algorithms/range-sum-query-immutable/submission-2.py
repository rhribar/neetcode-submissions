class NumArray:

    def __init__(self, nums: List[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        result = 0

        right_boundary = right + 1
        arr = self.nums[left:right_boundary]
        for index, num in enumerate(arr):
            print(num)
            result += num

        return result
        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)