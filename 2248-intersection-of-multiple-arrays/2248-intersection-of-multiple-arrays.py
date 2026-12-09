from collections import Counter

class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        new = []
        freq = Counter(num for sub in nums for num in sub)
        
        for num, count in freq.items():
            if count == len(nums):
                new.append(num)
                
        return sorted(new)
