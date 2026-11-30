class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        mod = 10**9 + 7
        n = len(adj)
        indegree = [0] * n

        for i in range(n):
            for j in adj[i]:
                indegree[j] += 1

        queue = []
        for i in range(n):
            if indegree[i] == 0:
                queue.append(i)

        dp = [0] * n
        dp[u] = 1

        front = 0
        while front < len(queue):
            node = queue[front]
            front += 1

            for nei in adj[node]:
                dp[nei] = (dp[nei] + dp[node]) % mod
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    queue.append(nei)

        return dp[v]