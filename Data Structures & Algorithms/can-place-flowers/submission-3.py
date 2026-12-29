class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        expanded_flowerbed = [0] + flowerbed + [0]

        for index in range(1, len(expanded_flowerbed) - 1):
            if expanded_flowerbed[index - 1] == 0 and expanded_flowerbed[index] == 0 and expanded_flowerbed[index + 1] == 0:
                expanded_flowerbed[index] = 1
                n -= 1

        return n <= 0
                
            