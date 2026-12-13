class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        new = []

        for i in nums:
            new.append(int(str(i)[::-1]))

        nums.extend(new)

        return len(set(nums))