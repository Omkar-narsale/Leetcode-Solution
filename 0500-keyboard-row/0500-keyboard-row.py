class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        r1 = "qwertyuiop"
        r2 = "asdfghjkl"
        r3 = "zxcvbnm"
        ans = []

        for word in words:
            w = word.lower()

            if (all(char in r1 for char in w) or
                all(char in r2 for char in w) or
                all(char in r3 for char in w)):
                ans.append(word)

        return ans