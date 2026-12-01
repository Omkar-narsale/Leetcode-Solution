class Solution:
    def tupleSameProduct(self, nums: list[int]) -> int:
        from collections import Counter
        product=Counter()
        n=len(nums)
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                product[nums[i]*nums[j]]+=1
        tup=0
        for count in product.values():
            if count>=2:
                tup+=4*count*(count-1)
        return tup
