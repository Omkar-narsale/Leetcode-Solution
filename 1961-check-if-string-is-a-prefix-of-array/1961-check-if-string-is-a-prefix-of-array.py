from itertools import accumulate

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        return s in accumulate(words)
