class Solution:
    def longestWord(self, words: list[str]) -> str:

        n=len(words)
        words.sort()
        st=set()

        ans=""
        for word in words:
            if len(word)==1 or word[:-1] in st:
                st.add(word)
                if len(word)>len(ans):
                    ans=word
        return ans
            




        