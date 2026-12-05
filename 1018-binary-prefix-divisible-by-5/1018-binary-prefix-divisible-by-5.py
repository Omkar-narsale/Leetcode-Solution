class Solution:
    def prefixesDivBy5(self, nums: list[int]) -> list[bool]:
        rem = 0
        ans = []

        for num in nums:
            rem = (rem * 2 + num) % 5

            if rem == 0:
                ans.append(True)
            else:
                ans.append(False)

        return ans