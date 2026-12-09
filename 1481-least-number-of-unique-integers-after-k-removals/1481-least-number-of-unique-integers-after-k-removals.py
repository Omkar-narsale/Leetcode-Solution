class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        from collections import Counter
        freq = Counter(arr)
        counts = sorted(freq.values())
        unique = len(counts)
        for count in counts:
            if k >= count:
                k -= count
                unique -= 1
            else:
                break

        return unique