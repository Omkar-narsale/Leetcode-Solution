class Solution:
    def longestWord(self, words: list[str]) -> str:
        ans = ''
        word_set = set(words)

        for word in words:
            all_prefix = [word[:i] for i in range(1, len(word) + 1)]

            if all(prefix in word_set for prefix in all_prefix):
                if len(word) > len(ans) or (len(word) == len(ans) and word < ans):
                    ans = word

        return ans