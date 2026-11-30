
import heapq

def manhattan(state, goal):
    h = 0

    for tile in range(1, 9):
        pos1 = state.index(tile)
        pos2 = goal.index(tile)

        h += abs(pos1 // 3 - pos2 // 3)
        h += abs(pos1 % 3 - pos2 % 3)

    return h


def solvable(state, goal):
    def inversions(board):
        arr = [x for x in board if x != 0]
        count = 0

        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                if arr[i] > arr[j]:
                    count += 1

        return count % 2

    return inversions(state) == inversions(goal)


def get_neighbors(state):
    blank = state.index(0)
    r, c = divmod(blank, 3)

    for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        nr, nc = r + dr, c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            pos = nr * 3 + nc
            temp = list(state)
            temp[blank], temp[pos] = temp[pos], temp[blank]
            yield tuple(temp)


def astar(start, goal):
    pq = []
    heapq.heappush(pq, (manhattan(start, goal), 0, start))

    parent = {start: None}
    distance = {start: 0}

    while pq:
        f, g, current = heapq.heappop(pq)

        if g != distance[current]:
            continue

        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]

            path.reverse()

            print("\nSolution Path:")

            for step, board in enumerate(path):
                print("Step", step)
                for i in range(0, 9, 3):
                    print(board[i:i+3])
                print()

            print("Total moves:", len(path) - 1)
            return

        for next_state in get_neighbors(current):
            new_cost = g + 1

            if new_cost < distance.get(next_state, float('inf')):
                distance[next_state] = new_cost
                parent[next_state] = current

                h = manhattan(next_state, goal)
                heapq.heappush(pq, (new_cost + h, new_cost, next_state))

    print("No solution found")


# Main program
print("\n\n")

start = tuple(map(int, input("Enter initial arrangement: ").split()))
goal = tuple(map(int, input("Enter target arrangement: ").split()))

if (len(start) != 9 or len(goal) != 9
        or sorted(start) != list(range(9))
        or sorted(goal) != list(range(9))):
    print("Invalid input")

elif not solvable(start, goal):
    print("Puzzle is not solvable")

else:
    astar(start, goal)

print("\n\n")