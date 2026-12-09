
class Solution:
    def largestValsFromLabels(self, values: list[int], labels: list[int], numWanted: int, useLimit: int) -> int:
        from collections import Counter
        new = list(zip(values, labels))
        new.sort(reverse=True)
        freq = Counter()
        total = 0
        count = 0
        for value, label in new:
            if freq[label] < useLimit:
                total += value
                freq[label] += 1
                count += 1
            if count == numWanted:
                break
        return total
