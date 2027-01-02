class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        results = []
        for i in range(len(number)):
            if number[i] == digit:
                new_num = number[:i] + number[i+1:]
                results.append(new_num)       
        return max(results)

