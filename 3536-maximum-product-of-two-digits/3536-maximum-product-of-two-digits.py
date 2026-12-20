class Solution:
    def maxProduct(self, n: int) -> int:
        digits=[int(digit) for digit in str(n)]
        digits.sort()
        return digits[-1]*digits[-2]