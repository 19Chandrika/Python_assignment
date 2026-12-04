# 40. Validate and complete a 9×9 Sudoku Board 
def validate_board(board):
    # Check rows
    for i in range(9):
        seen = set()

        for j in range(9):
            num = board[i][j]

            if num != '.':
                if num in seen:
                    return False, f"Duplicate {num} in row {i + 1}"
                seen.add(num)

    # Check columns
    for j in range(9):
        seen = set()

        for i in range(9):
            num = board[i][j]

            if num != '.':
                if num in seen:
                    return False, f"Duplicate {num} in column {j + 1}"
                seen.add(num)

    # Check 3x3 boxes
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            seen = set()

            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    num = board[i][j]

                    if num != '.':
                        if num in seen:
                            return False, "Duplicate in 3x3 box"
                        seen.add(num)

    return True, "Valid Sudoku"

def solve_sudoku(board):
    for i in range(9):
        for j in range(9):

            if board[i][j] == '.':
                for num in '123456789':

                    board[i][j] = num

                    valid, _ = validate_board(board)

                    if valid and solve_sudoku(board):
                        return True

                    board[i][j] = '.'

                return False

    return True


def print_board(board):
    for row in board:
        print(" ".join(row))

board = []

for _ in range(9):
    row = input().split()
    board.append(row)

valid, reason = validate_board(board)

if not valid:
    print("False:", reason)

elif solve_sudoku(board):
    print("Completed Sudoku:")
    print_board(board)

else:
    print("No solution exists")