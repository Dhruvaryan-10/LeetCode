from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)
        
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1
            
        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start = node
                break
                
        path = []
        stack = [start]
        while stack:
            while adj[stack[-1]]:
                stack.append(adj[stack[-1]].pop())
            path.append(stack.pop())
            
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]