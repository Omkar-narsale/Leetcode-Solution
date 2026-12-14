class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from collections import Counter
        freq=Counter(nums)
        ans=0
        for i in freq.values():
            if i==1:
                return -1
            ans+=(i+2)//3
        return ans 