class Solution:
	def isCycle(self, adj: list) -> bool:
		# Code here
	    n = len(adj)
        visited = [False] * n

        for start in range(n):
            if visited[start]:
                continue

            queue = [(start, -1)]
            visited[start] = True
            front = 0

            while front < len(queue):
                node, parent = queue[front]
                front += 1
    
                for nei in adj[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        queue.append((nei, node))
                    elif nei != parent:
                        return True

        return False