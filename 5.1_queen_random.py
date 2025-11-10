import random

def solveNQueens(n: int, first_queen_col: int):
    col = set()
    posDiag = set()
    negDiag = set()
    res = []
    board = [["."] * n for _ in range(n)]

    def backtrack(r):
        if r == n:
            res.append(["".join(row) for row in board])
            return

        columns = list(range(n))
        random.shuffle(columns)  # Randomize column order for each row

        for c in columns:
            if c in col or (r + c) in posDiag or (r - c) in negDiag:
                continue

            col.add(c)
            posDiag.add(r + c)
            negDiag.add(r - c)
            board[r][c] = "Q"

            backtrack(r + 1)

            col.remove(c)
            posDiag.remove(r + c)
            negDiag.remove(r - c)
            board[r][c] = "."

    # Randomly place the first queen
    col.add(first_queen_col)
    posDiag.add(0 + first_queen_col)
    negDiag.add(0 - first_queen_col)
    board[0][first_queen_col] = "Q"

    backtrack(1)
    return res


if __name__ == "__main__":
    n = 8
    first_queen_col = random.randint(0, n - 1)  # Random first queen column
    print(f"First Queen placed at column {first_queen_col}\n")

    solutions = solveNQueens(n, first_queen_col)

    if solutions:
        chosen = random.choice(solutions)  # Pick a random valid solution
        for row in chosen:
            print(" ".join(row))
    else:
        print("No valid solution found.")
