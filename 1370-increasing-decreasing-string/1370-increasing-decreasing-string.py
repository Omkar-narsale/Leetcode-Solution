from collections import Counter
import string

class Solution:
    def sortString(self, s: str) -> str:
        freq = Counter(s)
        new = []
        alphabet = string.ascii_lowercase 
        
        while len(new) < len(s):
            # Step 1: Pick smallest to largest ('a' -> 'z')
            for ch in alphabet:
                if freq[ch] > 0:
                    new.append(ch)
                    freq[ch] -= 1
                    
            # Step 2: Pick largest to smallest ('z' -> 'a')
            for ch in reversed(alphabet):
                if freq[ch] > 0:
                    new.append(ch)
                    freq[ch] -= 1
                    
        return "".join(new)
