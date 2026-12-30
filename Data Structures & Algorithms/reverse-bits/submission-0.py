class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0

        for _ in range(32):
            # Make room for the next reversed bit.
            result <<= 1

            # Copy n's rightmost bit into result.
            result |= n & 1

            # Move to n's next bit.
            n >>= 1

        return result