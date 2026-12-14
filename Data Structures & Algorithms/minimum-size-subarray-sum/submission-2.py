class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L, length = 0, float("inf")
        total = 0
        for R in range(len(nums)):
            total += nums[R]
            while total >= target:
                length = min(R - L + 1, length)
                total -= nums[L]
                L += 1
        return 0 if length == float("inf") else length
        