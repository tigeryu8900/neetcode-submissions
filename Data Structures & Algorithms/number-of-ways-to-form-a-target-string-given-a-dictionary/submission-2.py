class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        if len(target) > (n := len(words[0])):
            return 0
        words = tuple(Counter(x) for x in zip(*words))
        dp = [1] * (n + 1)
        for i, c in enumerate(target):
            for j in range(n - 1, i - 1, -1):
                dp[j] = dp[j - 1] * words[j][c] % 1000000007
            for j in range(i + 1, n):
                dp[j] = (dp[j - 1] + dp[j]) % 1000000007
        return dp[-2]
