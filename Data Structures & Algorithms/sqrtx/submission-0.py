class Solution:
    def mySqrt(self, x: int) -> int:
        
        left = 0
        right = x
        answer = 0

        while left <= right:
            middle = (left + right) // 2

            square = middle * middle

            if square < x:
                answer = middle
                left = middle + 1
            elif square > x:
                right = middle - 1
            elif square == x:
                return middle

        return answer