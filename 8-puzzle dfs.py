
def dfs(start, goal):
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)
        zero = state.index(0)
        row, col = divmod(zero, 3)

        moves = [
            (-1, 0), (1, 0),
            (0, -1), (0, 1)
        ]

        for dr, dc in moves:
            nr, nc = row + dr, col + dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                new_pos = nr * 3 + nc
                new_state = list(state)

                new_state[zero], new_state[new_pos] = (
                    new_state[new_pos], new_state[zero]
                )

                stack.append((tuple(new_state), path + [state]))

    return None


def main():
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    result = dfs(start, goal)

    if result:
        print("Solution found:")
        for state in result:
            for i in range(0, 9, 3):
                print(state[i:i+3])
            print()
    else:
        print("No solution found")


if __name__ == "__main__":
    main()
