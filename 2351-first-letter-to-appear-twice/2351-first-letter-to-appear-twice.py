class Solution:
    def repeatedCharacter(self, s: str) -> str:
        freq={}
        for char in s:
            freq[char]=freq.get(char,0)+1
            if freq[char]==2:
                return char
                break
            
        