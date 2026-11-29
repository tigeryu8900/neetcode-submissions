class Solution:
    def largestIsland(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        for i in range(1, m):
            if grid[i][0]:
                if type(v := grid[i - 1][0]) is tuple:
                    grid[v[0]][0] += 1
                    grid[i][0] = v
                elif v:
                    grid[i - 1][0] += 1
                    grid[i][0] = i - 1, 0
        for j in range(1, n):
            if grid[0][j]:
                if type(v := grid[0][j - 1]) is tuple:
                    grid[0][v[1]] += 1
                    grid[0][j] = v
                elif v:
                    grid[0][j - 1] += 1
                    grid[0][j] = 0, j - 1

        def find(i: int, j: int) -> tuple[tuple[int, int], int]:
            u0 = grid[i][j]
            if type(u0) is tuple:
                while type(v0 := grid[u0[0]][u0[1]]) is tuple:
                    u0 = v0
                grid[i][j] = u0
                return u0, v0
            return (i, j), u0

        for i in range(1, m):
            for j in range(1, n):
                if grid[i][j]:
                    u0, v0 = find(i - 1, j)
                    u1, v1 = find(i, j - 1)
                    if v0:
                        if v1:
                            if u0 == u1:
                                grid[u0[0]][u0[1]] += 1
                                grid[i][j] = u0
                            elif v0 > v1:
                                grid[u0[0]][u0[1]] += v1 + 1
                                grid[u1[0]][u1[1]] = u0
                                grid[i][j] = u0
                            else:
                                grid[u1[0]][u1[1]] += v0 + 1
                                grid[u0[0]][u0[1]] = u1
                                grid[i][j] = u1
                        else:
                            grid[u0[0]][u0[1]] += 1
                            grid[i][j] = u0
                    elif v1:
                        grid[u1[0]][u1[1]] += 1
                        grid[i][j] = u1
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    ans = max(ans, find(i, j)[1])
                else:
                    t = set()
                    c = 1
                    if i > 0:
                        u, v = find(i - 1, j)
                        t.add(u)
                        c += v
                    if i < m - 1:
                        u, v = find(i + 1, j)
                        if u not in t:
                            t.add(u)
                            c += v
                    if j > 0:
                        u, v = find(i, j - 1)
                        if u not in t:
                            t.add(u)
                            c += v
                    if j < n - 1:
                        u, v = find(i, j + 1)
                        if u not in t:
                            c += v
                    ans = max(ans, c)
        return ans
