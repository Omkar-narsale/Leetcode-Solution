class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(key=abs, reverse=True)
        return abs(nums[0]) * abs(nums[1]) * 100000
