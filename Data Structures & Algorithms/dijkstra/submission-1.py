class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        # what data structure do we need?
        # shortest, min_heap, adj list
        adj = {i: [] for i in range(n)}
        for s, dst, weight in edges:
            adj[s].append([weight, dst])
        shortest = {}
        min_heap = [[0, src]]
        # BST
        while min_heap:
            # pop
            w1, n1 = heapq.heappop(min_heap)
            if n1 in shortest:
                continue
            shortest[n1] = w1
            for w2, n2 in adj[n1]:
                heapq.heappush(min_heap, [w1+w2, n2])
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        return shortest
