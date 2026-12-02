class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        n = len(adj)
        color = [-1] * n

        for start in range(n):
            if color[start] != -1:
                continue

            queue = [start]
            color[start] = 0
            front = 0

            while front < len(queue):
                node = queue[front]
                front += 1

                for nei in adj[node]:
                    if color[nei] == -1:
                        color[nei] = 1 - color[node]
                        queue.append(nei)
                    elif color[nei] == color[node]:
                        return False

        return True