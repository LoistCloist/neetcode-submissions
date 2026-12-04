import heapq

class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        # shortest path + min_heap
        shortest = {}
        min_heap = [[0, src]]
        # create the adjacency list
        adj = {i: [] for i in range(n)}
        for src, dst, weight in edges:
            adj[src].append([weight, dst])
        # start BFS
        while min_heap:
            w1, n1 = heapq.heappop(min_heap)
            # set shortest path greedily.
            if n1 in shortest:
                continue
            shortest[n1] = w1
            # Then push each node in adjacency list.
            for w2, n2 in adj[n1]:
                if n2 in shortest:
                    continue
                heapq.heappush(min_heap, [w1+w2, n2])
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1
        return shortest