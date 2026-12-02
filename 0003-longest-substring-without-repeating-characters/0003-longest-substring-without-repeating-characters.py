class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        new=[]
        x=0
        for index,char in enumerate(s):
            while char in new:
                new.pop(0)
            new.append(char)
            x=max(x,len(new))
        return x