class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        start = 0
        end = len(numbers) - 1

        while start <= end:
            candidate = numbers[end] + numbers[start]

            if candidate == target:
                return [start + 1, end + 1]
            elif candidate > target:
                end -= 1
            else:
                start += 1

        return []