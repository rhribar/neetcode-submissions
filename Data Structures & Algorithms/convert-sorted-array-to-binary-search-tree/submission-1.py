class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        
        def build(left, right):
            if left > right:
                return None

            middle = (left + right) // 2

            current = TreeNode(nums[middle])

            current.left = build(left, middle - 1)
            current.right = build(middle + 1, right)

            return current

        return build(0, len(nums) - 1)
