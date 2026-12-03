
import random


def heuristic(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                conflicts += 1

    return conflicts


def hill_climbing(n):
    board = [random.randint(0, n - 1) for _ in range(n)]

    while True:
        current = heuristic(board)

        if current == 0:
            return board

        best_board = board[:]
        best_score = current

        for col in range(n):
            for row in range(n):
                if row != board[col]:
                    new_board = board[:]
                    new_board[col] = row

                    score = heuristic(new_board)

                    if score < best_score:
                        best_score = score
                        best_board = new_board

        if best_score >= current:
            return None

        board = best_board


def main():
    n = 4
    result = hill_climbing(n)

    if result:
        print("Solution found:")
        for row in range(n):
            print(" ".join(
                "Q" if result[col] == row else "."
                for col in range(n)
            ))
    else:
        print("Local minimum reached. No solution found.")


if __name__ == "__main__":
    main()
