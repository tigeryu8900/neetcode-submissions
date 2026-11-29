class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        prev = [False] * (n + 1)
        curr = [False] * (n + 1)
        prev[n] = True
        j = n - 2
        while j >= 0 and p[j + 1] == "*" and prev[j + 2]:
            prev[j] = True
            j -= 2
        for i in range(m - 1, -1, -1):
            curr[n - 1] = i < m and (p[n - 1] == s[i] or p[n - 1] == ".") and prev[n]
            for j in range(n - 2, -1, -1):
                curr[j] = (
                    curr[j + 2] or (i < m and (p[j] == s[i] or p[j] == ".") and prev[j])
                    if p[j + 1] == "*"
                    else i < m and (p[j] == s[i] or p[j] == ".") and prev[j + 1]
                )
            prev, curr = curr, prev
            curr[n] = False
        return prev[0]
