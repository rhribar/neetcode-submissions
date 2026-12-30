class Solution:
    def countBits(self, n: int) -> List[int]:
        bits = [0] * (n + 1)

        for number in range(1, n + 1):
            # number >> 1 removes the last binary bit.
            # number & 1 tells whether that last bit was 1.
            bits[number] = bits[number >> 1] + (number & 1)

        return bits