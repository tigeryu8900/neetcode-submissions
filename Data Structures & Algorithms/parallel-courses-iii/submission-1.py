class Solution:
    def minimumTime(self, n: int, relations: list[list[int]], time: list[int]) -> int:
        ind = [0] * n
        adj = [[] for _ in range(n)]
        for u, v in relations:
            adj[u - 1].append(v - 1)
            ind[v - 1] += 1
        
        dist = [0] * n
        Q = collections.deque()
        for u in range(n):
            if ind[u] == 0:
                dist[u] = time[u]
                Q.append(u)
        
        while Q:
            u = Q.popleft()
            for v in adj[u]:
                dist[v] = max(dist[v], dist[u] + time[v])
                ind[v] -= 1
                if not ind[v]:
                    Q.append(v)
        return max(dist)