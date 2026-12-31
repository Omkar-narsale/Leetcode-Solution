from collections import Counter
from itertools import chain

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq = Counter(chain.from_iterable(edges))
        return freq.most_common(1)[0][0]
