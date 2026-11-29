class Solution:
    def minimumTime(self, n: int, relations: list[list[int]], time: list[int]) -> int:
        ind = [0] * n
        adj = [[] for _ in range(n)]
        for u, v in relations:
            adj[u - 1].append(v - 1)
            ind[v - 1] += 1
        Q = [(time[u], u) for u, i in enumerate(ind) if not i]
        heapq.heapify(Q)
        ans = 0
        while Q:
            d, u = heapq.heappop(Q)
            ans = max(ans, d)
            for v in adj[u]:
                ind[v] -= 1
                if not ind[v]:
                    heapq.heappush(Q, (d + time[v], v))
        return ans
