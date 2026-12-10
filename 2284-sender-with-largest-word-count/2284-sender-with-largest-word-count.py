class Solution:
    def largestWordCount(self, messages: list[str], senders: list[str]) -> str:
        word_count = {}
        
        for message, sender in zip(messages, senders):
            words = len(message.split())
            word_count[sender] = word_count.get(sender, 0) + words
            
        top_sender = max(word_count, key=lambda s: (word_count[s], s))
        return top_sender
