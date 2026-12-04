from collections import deque, defaultdict
class Solution:

    def numIslands(self, grid: List[List[str]]) -> int:
        def outOfBounds(grid, row, col):
            if row > len(grid)-1 or row < 0:
                return True
            if col > len(grid[0])-1 or col < 0:
                return True
            return False
        visited = defaultdict(bool)
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1" and not visited[(i, j)]:
                    count += 1
                    queue = deque([(i, j)])
                    while queue:
                        curr = queue.popleft()
                        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                        for d in directions:
                            row = curr[0] + d[0]
                            col = curr[1] + d[1]
                            if outOfBounds(grid, row, col):
                                continue
                            if grid[row][col] == "1" and not visited[(row, col)]:
                                queue.append((row, col))
                                visited[(row, col)] = True
        return count

