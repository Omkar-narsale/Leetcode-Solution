class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        count=0
        tot=0
        for i in costs:
            tot+=i
            if tot<=coins:
                count+=1
            else:
                break
        return count
    
