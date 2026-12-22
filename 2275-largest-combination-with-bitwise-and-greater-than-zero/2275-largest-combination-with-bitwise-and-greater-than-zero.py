class Solution:
    def largestCombination(self, candidates: list[int]) -> int:
        max_count = 0
        for i in range(24):
            count = 0
            for num in candidates:
                count += (num >> i) & 1
            max_count = max(count, max_count)
        return max_count
