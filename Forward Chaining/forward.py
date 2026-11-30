
KB = {
    ("Student", "Alice"),
    ("Enrolled", "Alice", "C1"),
    ("Completed", "C1"),
    ("HasAssignment", "Alice", "C1")
}


def forward_chaining(KB, query):
    while True:
        inferred = set()

        for fact in KB:
            if fact[0] == "Completed":
                inferred.add(("CourseFinished", fact[1]))

        for fact in KB:
            if fact[0] == "Enrolled":
                student, course = fact[1:]

                if ("CourseFinished", course) in KB:
                    inferred.add(("Passed", student, course))

        for fact in KB:
            if fact[0] == "Student":
                name = fact[1]

                for passed in KB:
                    if passed[0] == "Passed":
                        person, course = passed[1:]

                        if person == name:
                            if ("HasAssignment", name, course) in KB:
                                inferred.add(("Eligible", name))

        inferred = inferred - KB

        if not inferred:
            break

        KB.update(inferred)

        if query in KB:
            return True

    return query in KB


query = ("Eligible", "Alice")

print("\n\n")

if forward_chaining(KB, query):
    print("Query proved: Alice is eligible.")
else:
    print("Query could not be proved.")

print("\n\n")
