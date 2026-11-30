
import random
import math


def objective(value):
    return value ** 2


def annealing_search(start, temperature, cooling):
    current = start
    optimum = start

    while temperature > 0.1:
        candidate = current + random.choice([-1, 1])
        difference = objective(candidate) - objective(current)

        if difference < 0 or random.random() < math.exp(-difference / temperature):
            current = candidate

        if objective(current) < objective(optimum):
            optimum = current

        temperature *= cooling

    return optimum


print("\n\n")

start = int(input("Enter starting point: "))
temp = float(input("Enter initial temperature: "))
cooling_rate = float(input("Enter cooling factor (0 to 1): "))

if temp <= 0 or not (0 < cooling_rate < 1):
    print("Invalid input values!")
else:
    result = annealing_search(start, temp, cooling_rate)

    print("Optimal solution:", result)
    print("Minimum function value:", objective(result))

print("\n\n")