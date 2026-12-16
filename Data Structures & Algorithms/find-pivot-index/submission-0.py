class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        left_sum, right_sum = 0, sum(nums)
        for i, n in enumerate(nums):
            right_sum -= n
            if left_sum == right_sum:
                return i
            left_sum += n
        return -1

            
        