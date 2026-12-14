from collections import Counter

class Solution:
    def getLargestOutlier(self, nums: List[int]) -> int:
        total = sum(nums)
        freq = Counter(nums)
        ans = float('-inf')

        for s in freq:
            x = total - 2*s

            if freq[x] > (s == x):
                ans = max(ans, x)

        return ans