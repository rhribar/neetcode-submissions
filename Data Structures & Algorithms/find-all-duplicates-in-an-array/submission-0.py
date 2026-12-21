class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        seen = dict()

        duplicates = []

        for num in nums:
            if num not in seen:
                seen[num] = True
            elif seen[num] == True:
                duplicates.append(num)
                seen[num] = False

        return duplicates

            

