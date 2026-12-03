
import random
import math


def heuristic(board):
    conflicts = 0

    for i in range(8):
        for j in range(i + 1, 8):
            if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                conflicts += 1

    return conflicts


def simulated_annealing():
    board = [random.randint(0, 7) for _ in range(8)]

    temperature = 100
    cooling_rate = 0.99

    while temperature > 0.1:
        current = heuristic(board)

        if current == 0:
            return board

        col = random.randint(0, 7)
        new_row = random.randint(0, 7)

        new_board = board[:]
        new_board[col] = new_row

        new_score = heuristic(new_board)
        difference = new_score - current

        if difference < 0 or random.random() < math.exp(-difference / temperature):
            board = new_board

        temperature *= cooling_rate

    if heuristic(board) == 0:
        return board

    return None


def main():
    result = simulated_annealing()

    if result:
        print("Solution found:")
        for row in range(8):
            print(" ".join(
                "Q" if result[col] == row else "."
                for col in range(8)
            ))
    else:
        print("Solution not found. Try again.")


if __name__ == "__main__":
    main()
