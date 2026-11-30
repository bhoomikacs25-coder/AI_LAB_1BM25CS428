
def depth_limited_search(graph, current, target, depth, route):
    if current == target:
        return route

    if depth == 0:
        return None

    for next_node in graph.get(current, []):
        if next_node not in route:
            result = depth_limited_search(
                graph, next_node, target,
                depth - 1, route + [next_node]
            )

            if result is not None:
                return result

    return None


def iterative_deepening(graph, source, destination, max_limit):
    for level in range(max_limit + 1):
        result = depth_limited_search(
            graph, source, destination, level, [source]
        )

        if result is not None:
            print("Solution path:", result)
            print("Path length:", len(result) - 1)
            return

    print("Destination not reachable within given depth")


print("\n\n")

graph = {}

total = int(input("Enter total number of vertices: "))

for _ in range(total):
    vertex = input("Enter vertex: ").strip()
    adjacent = input(
        f"Enter connected vertices of {vertex}: "
    ).split()

    graph[vertex] = adjacent

source = input("Enter source vertex: ").strip()
destination = input("Enter destination vertex: ").strip()
limit = int(input("Enter depth limit: "))

iterative_deepening(graph, source, destination, limit)

print("\n\n")
