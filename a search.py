
import heapq


def heuristic(state, goal):
    distance = 0

    for i in range(9):
        if state[i] != 0:
            goal_pos = goal.index(state[i])
            r1, c1 = divmod(i, 3)
            r2, c2 = divmod(goal_pos, 3)
            distance += abs(r1-r2) + abs(c1-c2)

    return distance


def get_neighbors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    neighbors = []

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = row + dr, col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            pos = nr * 3 + nc
            new_state = list(state)
            new_state[zero], new_state[pos] = (
                new_state[pos], new_state[zero]
            )
            neighbors.append(tuple(new_state))

    return neighbors


def astar(start, goal):
    pq = [(heuristic(start, goal), 0, start, [start])]
    visited = set()

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == goal:
            return path

        if state in visited:
            continue

        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                new_g = g + 1
                new_f = new_g + heuristic(neighbor, goal)

                heapq.heappush(
                    pq, (new_f, new_g, neighbor, path + [neighbor])
                )

    return None


def main():
    start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

    result = astar(start, goal)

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
