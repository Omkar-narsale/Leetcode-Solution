class Solution:
    def hIndex(self, citations: list[int]) -> int:
        h=0
        citations.sort(reverse=True)
        for index,char in enumerate(citations):
            if char>=index+1:
                h=index+1
        return h

