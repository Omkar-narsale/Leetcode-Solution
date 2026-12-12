class Solution:
    def similarPairs(self, words: list[str]) -> int:
        sets=[set(w) for w in words]
        c=0
        for i in range(len(sets)):
            for j in range(i+1,len(sets)):
                if sets[i]==sets[j]:
                    c+=1
        return c
