
# Knowledge Base in CNF

C1 = [(True, "Human", ("?x",)),
      (False, "Mortal", ("?x",))]

C2 = [(True, "Human", ("Socrates",))]

C3 = [(False, "Mortal", ("Socrates",))]

KB = [C1, C2, C3]


def format_literal(literal):
    neg, predicate, args = literal
    text = predicate + "(" + ", ".join(args) + ")"

    if neg:
        return "~" + text

    return text


def format_clause(clause):
    if not clause:
        return "EMPTY CLAUSE (□)"

    return " OR ".join(format_literal(x) for x in clause)


print("\n\nKNOWLEDGE BASE IN CNF\n")

for i, clause in enumerate(KB, 1):
    print("C" + str(i) + ":", format_clause(clause))


def is_variable(term):
    return term.startswith("?")


def substitute(term, mapping):
    while is_variable(term) and term in mapping:
        term = mapping[term]

    return term


def unify(term1, term2, mapping):
    term1 = substitute(term1, mapping)
    term2 = substitute(term2, mapping)

    if term1 == term2:
        return True

    if is_variable(term1):
        mapping[term1] = term2
        return True

    if is_variable(term2):
        mapping[term2] = term1
        return True

    return False


def apply_substitution(literal, mapping):
    neg, predicate, args = literal

    new_args = tuple(
        substitute(arg, mapping) for arg in args
    )

    return (neg, predicate, new_args)


def resolve(clause1, clause2):
    for i, lit1 in enumerate(clause1):
        for j, lit2 in enumerate(clause2):

            neg1, pred1, args1 = lit1
            neg2, pred2, args2 = lit2

            if pred1 != pred2 or neg1 == neg2:
                continue

            if len(args1) != len(args2):
                continue

            mapping = {}
            success = True

            for a, b in zip(args1, args2):
                if not unify(a, b, mapping):
                    success = False
                    break

            if success:
                remaining = (
                    clause1[:i] + clause1[i+1:] +
                    clause2[:j] + clause2[j+1:]
                )

                result = [
                    apply_substitution(lit, mapping)
                    for lit in remaining
                ]

                result = list(dict.fromkeys(result))
                return result

    return None


print("\nRESOLUTION PROCESS\n")

proof = []


def perform_resolution(id1, id2, clause1, clause2, new_id):
    if clause1 is None or clause2 is None:
        print("Previous resolution failed!")
        return None

    result = resolve(clause1, clause2)

    print("Resolving C" + str(id1) + " and C" + str(id2))

    if result is None:
        print("Resolution failed!")
        return None

    print("C" + str(new_id) + ":", format_clause(result))
    print()

    proof.append((new_id, id1, id2, result))

    return result


# Resolve the clauses

C4 = perform_resolution(1, 2, C1, C2, 4)

C5 = perform_resolution(4, 3, C4, C3, 5)


print("FINAL RESULT")

if C5 == []:
    print("Empty clause generated: □")
    print("Contradiction obtained.")
    print("QUERY PROVED SUCCESSFULLY!")
    print("\nSocrates is mortal.")
else:
    print("Query could not be proved.")

print("\n\n")
