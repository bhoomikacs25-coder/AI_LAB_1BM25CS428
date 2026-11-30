
import heapq

def a_star(graph, h, source, destination):
    pq = [(h[source], 0, source)]
    distance = {source: 0}
    parent = {source: None}
    explored = set()

    while pq:
        f, g, current = heapq.heappop(pq)

        if current in explored:
            continue

        explored.add(current)

        if current == destination:
            path = []
            node = destination

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()

            print("Optimal route:", path)
            print("Path length:", g)
            return

        for next_node, weight in graph[current]:
            cost = g + weight

            if cost < distance.get(next_node, float('inf')):
                distance[next_node] = cost
                parent[next_node] = current

                priority = cost + h[next_node]
                heapq.heappush(pq, (priority, cost, next_node))

    print("Destination cannot be reached.")


# Input section
graph = {}
h = {}
print("\n\n")
count = int(input("How many vertices? "))

for i in range(count):
    name = input("Vertex name: ")
    h[name] = int(input("Heuristic for " + name + ": "))
    graph[name] = []

edges = int(input("Number of connections: "))

for i in range(edges):
    a, b, w = input("Enter two vertices and weight: ").split()
    w = int(w)

    graph[a].append((b, w))
    graph[b].append((a, w))

source = input("Starting vertex: ")
destination = input("Target vertex: ")

print("\n\nSearching for the best route...")

a_star(graph, h, source, destination)

print("\n\n")
