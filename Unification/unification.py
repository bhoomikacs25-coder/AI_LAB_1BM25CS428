
def check_occurrence(variable, expression, substitutions):
    if isinstance(expression, str):
        while expression in substitutions:
            expression = substitutions[expression]

        return expression == variable

    if isinstance(expression, list):
        return any(
            check_occurrence(variable, item, substitutions)
            for item in expression
        )

    return False


def unification(first, second, substitutions=None):
    if substitutions is None:
        substitutions = {}

    while isinstance(first, str) and first in substitutions:
        first = substitutions[first]

    while isinstance(second, str) and second in substitutions:
        second = substitutions[second]

    if first == second:
        return substitutions

    if isinstance(first, str) and first.islower():
        if check_occurrence(first, second, substitutions):
            return None

        substitutions[first] = second
        return substitutions

    if isinstance(second, str) and second.islower():
        if check_occurrence(second, first, substitutions):
            return None

        substitutions[second] = first
        return substitutions

    if isinstance(first, list) and isinstance(second, list):
        if len(first) != len(second) or first[0] != second[0]:
            return None

        for item1, item2 in zip(first[1:], second[1:]):
            substitutions = unification(item1, item2, substitutions)

            if substitutions is None:
                return None

        return substitutions

    return None


# Main program
print("\n\n")

expression1 = ["Likes", "a", "b"]
expression2 = ["Likes", "John", "x"]

answer = unification(expression1, expression2)

if answer is not None:
    print("Unification completed successfully!")
    print("Resulting substitutions:", answer)
else:
    print("Expressions cannot be unified.")

print("\n\n")