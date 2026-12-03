class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        t_iter = iter(t)
        for char in s:
            if char not in t_iter:
                return False
        return True
