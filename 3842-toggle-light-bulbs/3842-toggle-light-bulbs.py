class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs.sort()
        from collections import Counter 
        freq=Counter(bulbs)
        new=[]
        for num,count in freq.items():
            if count%2==1:
                new.append(num)
        return new
