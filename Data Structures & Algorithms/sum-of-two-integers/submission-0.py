class Solution:
    def getSum(self, a: int, b: int) -> int:
        mask = 0xFFFFFFFF
        max_int = 0x7FFFFFFF

        while b != 0:
            sum_without_carry = (a ^ b) & mask
            carry = ((a & b) << 1) & mask

            a = sum_without_carry
            b = carry

        # Convert the 32-bit result back to a signed integer.
        return a if a <= max_int else ~(a ^ mask)