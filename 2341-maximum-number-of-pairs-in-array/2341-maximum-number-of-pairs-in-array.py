class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        from collections import Counter

        freq = Counter(nums)
        pairs = 0
        leftover = 0

        for num, count in freq.items():
            pairs += count // 2
            leftover += count % 2

        return [pairs, leftover]