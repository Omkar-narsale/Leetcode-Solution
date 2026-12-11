from collections import Counter

class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        counts = Counter(nums)
        new = []
        for x in nums:
            if (x + 1 not in counts) and (x - 1 not in counts) and counts[x] == 1:
                new.append(x)
        return new
