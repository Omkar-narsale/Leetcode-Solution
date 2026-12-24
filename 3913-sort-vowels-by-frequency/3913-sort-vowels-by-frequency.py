from collections import Counter

class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"

        # 1. Count vowels
        count = Counter(ch for ch in s if ch in vowels)

        # 2. Store vowel positions
        positions = []
        for i, ch in enumerate(s):
            if ch in vowels:
                positions.append(i)

        # 3. Sort vowels by frequency (descending)
        sorted_vowels = sorted(
            count.items(),
            key=lambda x: x[1],
            reverse=True
        )

        # 4. Expand vowels according to frequency
        vowel_order = []
        for ch, freq in sorted_vowels:
            vowel_order.extend([ch] * freq)

        # 5. Convert string into list
        arr = list(s)

        # 6. Replace vowels at original positions
        for i, ch in zip(positions, vowel_order):
            arr[i] = ch

        return "".join(arr)