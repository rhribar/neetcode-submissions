class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        index = 0
        count = 0

        while index < len(flowerbed):
            left_empty = index == 0 or flowerbed[index - 1] == 0
            right_empty = index == len(flowerbed) - 1 or flowerbed[index + 1] == 0

            if flowerbed[index] == 0 and left_empty and right_empty:
                count += 1
                index += 2
            else:
                index += 1

        return count >= n