
import random

SIZE = 8


# Generate a random arrangement of queens
def create_board():
    positions = list(range(SIZE))
    random.shuffle(positions)
    return positions


# Calculate the number of conflicts
def calculate_cost(positions):
    count = 0

    for col1 in range(SIZE):
        for col2 in range(col1 + 1, SIZE):
            if (positions[col1] == positions[col2] or
                abs(positions[col1] - positions[col2]) == abs(col1 - col2)):
                count += 1

    return count


def hill_climb():
    while True:
        state = create_board()

        while True:
            cost = calculate_cost(state)

            if cost == 0:
                return state

            next_state = None
            minimum = cost

            for c in range(SIZE):
                for r in range(SIZE):
                    if state[c] != r:
                        temp = state[:]
                        temp[c] = r

                        new_cost = calculate_cost(temp)

                        if new_cost < minimum:
                            minimum = new_cost
                            next_state = temp

            if next_state is None:
                break

            state = next_state


# Display the final chessboard
def display_board(state):
    for r in range(SIZE):
        line = ""
        for c in range(SIZE):
            if state[c] == r:
                line += "Q "
            else:
                line += ". "
        print(line)


answer = hill_climb()

print("\n\n")
print("Final arrangement:", answer)
print("Number of conflicts:", calculate_cost(answer))

print("\nChessboard:")
display_board(answer)
print("\n\n")