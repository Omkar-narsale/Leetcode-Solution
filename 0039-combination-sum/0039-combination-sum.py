class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        dp = [[] for _ in range(target + 1)]
        dp[0] = [[]]

        for num in candidates:
            for total in range(num, target + 1):
                for comb in dp[total - num]:
                    dp[total].append(comb + [num])

        return dp[target]