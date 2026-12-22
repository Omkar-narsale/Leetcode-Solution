class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        freq=Counter(s)
        d=len(freq)-k
        if d<=0:
            return 0 
        else:
            counts=sorted(freq.values())
            return sum(counts[:d])

