class Solution:
    def minimumLength(self, s: str) -> int:
        from collections import Counter
        ans=0
        freq=Counter(s)
        for char,count in freq.items():
            if count<=2:
                ans+=count
            elif count%2==0:
                ans+=2
            else:
                ans+=1
        return ans