class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        
        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2
            curr = TreeNode(nums[mid])

            curr.left = build(left, mid - 1)
            curr.right = build(mid + 1, right)

            return curr

        return build(0, len(nums) - 1)