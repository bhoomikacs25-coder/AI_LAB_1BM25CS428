
from nltk.sem.logic import Expression
from nltk.sem.skolemize import skolemize

def fol_to_cnf(formula):
    expr = Expression.fromstring(formula)
    result = skolemize(expr)
    return result


# Main program
print("\n\n")

fol = input("Enter a First Order Logic expression: ")

try:
    result = fol_to_cnf(fol)
    print("Original Expression:", fol)
    print("After Skolemization:", result)

except Exception as e:
    print("Invalid expression:", e)

print("\n\n")
