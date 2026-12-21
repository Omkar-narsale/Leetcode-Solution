from collections import Counter
from typing import List
class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        freq = Counter(nums)
        count_of_freq = Counter(freq.values())
        for num in nums:
            if count_of_freq[freq[num]] == 1:
                return num
        return -1
