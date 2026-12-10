class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        for i, num in enumerate(nums):
            pos[num] = i
        for old, new in operations:
            idx = pos[old]
            nums[idx] = new
            pos[new] = idx
            del pos[old]
        return nums