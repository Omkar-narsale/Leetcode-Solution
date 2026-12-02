class Solution:
    def hIndex(self, citations: list[int]) -> int:
        citations.sort(reverse=True)
        h = 0

        for index, char in enumerate(citations):
            if char >= index + 1:
                h = index + 1

        return h
