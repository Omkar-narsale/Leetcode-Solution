class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        from collections import Counter
        freq=Counter(tasks)
        ans=0
        for i in freq.values():
            if i==1:
                return -1
            ans+=(i+2)//3
        return ans 

