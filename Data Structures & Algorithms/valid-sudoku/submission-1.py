class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Check rows
        for i in range(len(board)):
            seen = set()
            for j in range(len(board[0])):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    print("row runs")
                    return False
                seen.add(board[i][j])
            
        for j in range(len(board[0])):
            seen = set()
            for i in range(len(board)):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    print("col runs")
                    return False
                seen.add(board[i][j])
        # How do we check the squares?
        for square in range(3):
            row_range = (square * 3) + 3
            for smth in range(3):
                col_range = (smth * 3) + 3
                seen = set()
                for i in range(square*3, row_range):
                    for j in range(smth * 3, col_range):
                        if board[i][j] == ".":
                            continue
                        if board[i][j] in seen:
                            print("square runs")
                            return False
                        seen.add(board[i][j])
        return True