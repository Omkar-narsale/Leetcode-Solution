class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0  # Must return, not print, to exit early

        left = 0
        c = 0
        prod = 1

        for right, val in enumerate(nums):
            prod *= val
            while prod >= k:
                prod //= nums[left]
                left += 1
            c += right - left + 1  # Aligned with 'while', outside the inner loop

        return c
