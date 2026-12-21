class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        from collections import Counter
        freq=Counter(word for sublist in responses for word in set(sublist))
        most=min(freq.items(),key=lambda x: (-x[1], x[0]))[0]
        return most
