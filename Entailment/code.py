
from itertools import product


def implication(a, b):
    return not a or b


def knowledge_base(p, q, r):
    return (
        implication(q, p)
        and implication(p, not q)
        and (q or r)
    )


def check_query(option, p, q, r):
    if option == 1:
        return r
    elif option == 2:
        return implication(r, p)
    elif option == 3:
        return implication(q, r)


def check_entailment(option):
    for p, q, r in product([False, True], repeat=3):
        kb_value = knowledge_base(p, q, r)
        query_value = check_query(option, p, q, r)

        if kb_value and not query_value:
            return False

    return True


def display_table():
    print("TRUTH TABLE\n")
    print("P Q R | Q->P P->!Q Q|R | KB")
    print("--------------------------------")

    for p, q, r in product([False, True], repeat=3):
        val1 = implication(q, p)
        val2 = implication(p, not q)
        val3 = q or r
        final = knowledge_base(p, q, r)

        convert = lambda x: "T" if x else "F"

        print(
            f"{convert(p)} {convert(q)} {convert(r)} |"
            f"   {convert(val1)}    {convert(val2)}    "
            f"{convert(val3)} | {convert(final)}"
        )


print("\n\n")

display_table()

print("\nENTAILMENT CHECK")

queries = {
    1: "R",
    2: "(R -> P)",
    3: "(Q -> R)"
}

for number, statement in queries.items():
    status = check_entailment(number)
    result = "YES" if status else "NO"

    print(f"KB entails {statement}: {result}")

print("\n\n")