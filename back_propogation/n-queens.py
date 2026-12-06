def solveNQueens(n):
    board = []

    for i in range(n):
        row = []
        for j in range(n):
            row.append(".")
        board.append(row)

    for row in range(n):
        placed = False

        for col in range(n):
            safe = True

            # Check column
            for i in range(row):
                if board[i][col] == "Q":
                    safe = False

            # Check upper-left diagonal
            i = row - 1
            j = col - 1

            while i >= 0 and j >= 0:
                if board[i][j] == "Q":
                    safe = False
                i -= 1
                j -= 1

            # Check upper-right diagonal
            i = row - 1
            j = col + 1

            while i >= 0 and j < n:
                if board[i][j] == "Q":
                    safe = False
                i -= 1
                j += 1

            if safe:
                board[row][col] = "Q"
                placed = True
                break

        if not placed:
            return []

    return ["".join(row) for row in board]


print(solveNQueens(4))
        
