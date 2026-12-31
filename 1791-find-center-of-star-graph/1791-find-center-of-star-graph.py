from collections import Counter
from itertools import chain

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # Flatten the 2D list into individual nodes before counting
        freq = Counter(chain.from_iterable(edges))
        
        # Extract the node from [(node, count)]
        return freq.most_common(1)[0][0]
