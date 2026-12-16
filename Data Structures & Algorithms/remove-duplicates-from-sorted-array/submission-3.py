class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return len(nums)
        L = 0
        for R in range(1, len(nums)):
            if nums[L] != nums[R]:
                if R - L > 1:
                    for i in range(R, L+1, -1):
                        nums[i], nums[i-1] = nums[i-1], nums[i]
                L += 1
        return L + 1

        

