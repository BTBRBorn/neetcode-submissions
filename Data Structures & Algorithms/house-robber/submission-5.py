#Top-down Recursive Approach
class Solution:
    def rob(self, nums: List[int]) -> int:
        def max_rob(i, cache):
            if i >= len(nums):
                return 0
            elif i == len(nums) - 1:
                return nums[i]
            if i in cache:
                return cache[i]
            cache[i+1] = max_rob(i+1, cache)
            cache[i+2] = max_rob(i+2, cache)
            cache[i] = max(cache[i+1], nums[i] + cache[i+2])
            return cache[i]
            
        return max_rob(0, {})

        