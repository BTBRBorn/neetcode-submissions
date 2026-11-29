# Decision Tree Solution
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs, comb = [], []
        def dt(index, total):
            if index == len(nums) or total > target:
                return

            if total == target:
                combs.append(comb.copy())
                return

            comb.append(nums[index])
            total += nums[index]
            dt(index, total)

            comb.pop()
            total -= nums[index]
            dt(index+1, total)
        dt(0, 0)
        return combs


