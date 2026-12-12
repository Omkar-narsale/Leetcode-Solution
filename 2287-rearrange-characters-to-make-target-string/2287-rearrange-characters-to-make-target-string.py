class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        from collections import Counter
        x=Counter(s)
        y=Counter(target)
        return min(x[ch]//y[ch] for ch in y)