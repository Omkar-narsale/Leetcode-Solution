class Solution:
    def maxSumDivThree(self, nums: list[int]) -> int:
        nums.sort()
        total_sum = sum(nums)
        rem = total_sum % 3

        if rem == 0:
            return total_sum

        rem1 = []
        rem2 = []

        for num in nums:
            if num % 3 == 1:
                rem1.append(num)
            elif num % 3 == 2:
                rem2.append(num)

        to_remove = float('inf')

        if rem == 1:
            if len(rem1) >= 1:
                to_remove = min(to_remove, rem1[0])
            if len(rem2) >= 2:
                to_remove = min(to_remove, rem2[0] + rem2[1])
        else:  # rem == 2
            if len(rem2) >= 1:
                to_remove = min(to_remove, rem2[0])
            if len(rem1) >= 2:
                to_remove = min(to_remove, rem1[0] + rem1[1])

        return total_sum - to_remove if to_remove != float('inf') else 0
