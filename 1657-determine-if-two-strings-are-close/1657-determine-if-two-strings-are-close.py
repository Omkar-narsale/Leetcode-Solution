class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        from collections import Counter 
        f1=Counter(word1)
        f2=Counter(word2)
        if set(f1.keys())==set(f2.keys()) and sorted(f1.values())==sorted(f2.values()):
            return True
        return False