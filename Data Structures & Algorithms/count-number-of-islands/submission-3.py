from collections import defaultdict, deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # bfs 
        explored = defaultdict(bool)
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and not explored[(i, j)]:
                    queue = deque([(i, j)])
                    while queue:
                        curr = queue.popleft()
                        for d in directions:
                            x = curr[0] + d[0]
                            y = curr[1] + d[1]
                            if x >= 0 and x < len(grid) and y >= 0 and y < len(grid[0]):
                                print("")
                            else:
                                continue
                            if grid[x][y] == "1" and not explored[(x, y)] :
                                queue.append((x, y))
                                explored[(x, y)] = True
                    count += 1
        return count
                        

                    