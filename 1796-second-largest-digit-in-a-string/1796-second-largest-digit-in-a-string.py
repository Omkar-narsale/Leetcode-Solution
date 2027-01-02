class Solution:
    def secondHighest(self, s: str) -> int:
        unique_digits = {int(c) for c in s if c.isdigit()}
        if len(unique_digits) < 2:
            return -1
        return sorted(unique_digits)[-2]
