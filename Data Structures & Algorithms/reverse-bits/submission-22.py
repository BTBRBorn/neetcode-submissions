class Solution:
    def reverseBits(self, n: int) -> int:
        reserved = 0
        exp = 31
        while n > 0:
            reserved += (2 ** exp) * (n & 1)
            n = n >> 1
            exp -= 1
        return reserved

        