class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        m = max(range(n), key=lambda x: height[x])
        ans = 0
        cur = 0
        for i in range(m):
            if cur < height[i]:
                cur = height[i]
            else:
                ans += cur - height[i]
        cur = 0
        for i in range(n - 1, m, -1):
            if cur < height[i]:
                cur = height[i]
            else:
                ans += cur - height[i]
        return ans
        