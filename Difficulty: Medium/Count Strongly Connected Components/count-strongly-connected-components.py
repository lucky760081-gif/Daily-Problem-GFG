class Solution:
    def countSCC(self, adj):
        # code here
        n = len(adj)
        visited = [False] * n
        order = []

        def dfs(node):
            visited[node] = True
            for nei in adj[node]:
                if not visited[nei]:
                    dfs(nei)
            order.append(node)

        for i in range(n):
            if not visited[i]:
                dfs(i)

        rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)

        visited = [False] * n

        def dfs2(node):
            visited[node] = True
            for nei in rev[node]:
                if not visited[nei]:
                    dfs2(nei)

        count = 0

        for node in reversed(order):
            if not visited[node]:
                dfs2(node)
                count += 1

        return count