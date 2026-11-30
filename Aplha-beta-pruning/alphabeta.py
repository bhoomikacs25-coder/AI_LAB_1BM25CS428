
def max_value(state, alpha, beta):
    if isinstance(state, int):
        return state

    v = float('-inf')

    for child in state:
        v = max(v, min_value(child, alpha, beta))

        if v >= beta:
            break

        alpha = max(alpha, v)

    return v


def min_value(state, alpha, beta):
    if isinstance(state, int):
        return state

    v = float('inf')

    for child in state:
        v = min(v, max_value(child, alpha, beta))

        if v <= alpha:
            break

        beta = min(beta, v)

    return v


def build_tree(values):
    if len(values) == 1:
        return values[0]

    mid = len(values) // 2
    return [build_tree(values[:mid]), build_tree(values[mid:])]


def alpha_beta(tree):
    return max_value(tree, float('-inf'), float('inf'))


# Main program
print("\n\n")

values = list(map(int, input("Enter 8 leaf values: ").split()))

if len(values) != 8:
    print("Please enter exactly 8 values.")
else:
    tree = build_tree(values)
    print("Game Tree:", tree)
    print("Optimal value:", alpha_beta(tree))

print("\n\n")
