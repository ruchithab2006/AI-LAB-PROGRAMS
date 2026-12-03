
def dls(graph, node, goal, depth, path):
    if node == goal:
        return path + [node]

    if depth == 0:
        return None

    for neighbor in graph[node]:
        if neighbor not in path:
            result = dls(
                graph, neighbor, goal,
                depth - 1, path + [node]
            )

            if result:
                return result

    return None


def ids(graph, start, goal, max_depth):
    for depth in range(max_depth + 1):
        print("Depth limit:", depth)

        result = dls(graph, start, goal, depth, [])

        if result:
            return result

    return None


def main():
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['G'],
        'F': [],
        'G': []
    }

    result = ids(graph, 'A', 'G', 5)

    if result:
        print("Solution path:", result)
    else:
        print("Goal not found")


if __name__ == "__main__":
    main()
