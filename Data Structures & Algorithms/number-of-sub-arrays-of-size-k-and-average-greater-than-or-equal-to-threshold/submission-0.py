class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        L, R = 0, k - 1
        total = sum(arr[i] for i in range(0, k-1))
        count = 0
        while R < len(arr):
            total += arr[R]
            if (total / k) >= threshold:
                count += 1
            total -= arr[L]
            L += 1
            R += 1
        return count
