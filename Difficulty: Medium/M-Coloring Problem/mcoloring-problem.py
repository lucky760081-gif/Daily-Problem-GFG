class Solution:
    def graphColoring(self, adj, m):
        # code here
        v = len(adj)
        color = [-1] * v

        def solve(node):
            if node == v:
                return True

            for c in range(m):
                valid = True

                for nei in adj[node]:
                    if color[nei] == c:
                        valid = False
                        break

                if valid:
                    color[node] = c

                    if solve(node + 1):
                        return True

                    color[node] = -1

            return False

        return solve(0)