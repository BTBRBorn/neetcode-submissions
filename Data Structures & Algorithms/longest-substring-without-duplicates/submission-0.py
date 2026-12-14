class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        L, longest = 0, 0
        for R in range(len(s)):
            while s[R] in window:
                window.remove(s[L])
                L += 1
            window.add(s[R])
            longest = max(len(window), longest)
        return longest

                

        