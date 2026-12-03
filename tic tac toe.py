
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check diagonals
    if all(board[i][i] == player for i in range(3)):
        return True

    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False


def tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    player = "X"

    print("TIC TAC TOE GAME")
    print("Enter row and column (0 to 2)")

    for turn in range(9):
        print_board(board)

        row = int(input("Enter row: "))
        col = int(input("Enter column: "))

        if row < 0 or row > 2 or col < 0 or col > 2:
            print("Invalid position! Try again.")
            continue

        if board[row][col] != " ":
            print("Cell already occupied! Try again.")
            continue

        board[row][col] = player

        if check_winner(board, player):
            print_board(board)
            print("Player", player, "wins!")
            return

        player = "O" if player == "X" else "X"

    print_board(board)
    print("Game is a Draw!")


tic_tac_toe()
