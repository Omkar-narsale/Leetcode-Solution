from collections import Counter

class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        c1 = Counter(nums1)
        c2 = Counter(nums2)
        diff = {}
        for v in set(nums1) | set(nums2):
            if (c1[v] + c2[v]) % 2 != 0:
                return -1
            diff[v] = abs(c1[v] - c2[v])
        return sum(diff.values()) // 4
