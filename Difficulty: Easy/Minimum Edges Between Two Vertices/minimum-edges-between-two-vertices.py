class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        V = len(adj)
        dist = [-1] * V
        dist[u] = 0
        queue = [u]
        front = 0

        while front < len(queue):
            node = queue[front]
            front += 1

            if node == v:
                return dist[node]

            for nei in adj[node]:
                if dist[nei] == -1:
                    dist[nei] = dist[node] + 1
                    queue.append(nei)

        return -1