class Solution:
    def minSteps(self, s: str, t: str) -> int:
        from collections import Counter
        c1=Counter(s)
        c2=Counter(t)
        ans=0
        for char in set(c1.keys()|c2.keys()):
            diff=abs(c1[char]-c2[char])
            ans+=diff
        return ans