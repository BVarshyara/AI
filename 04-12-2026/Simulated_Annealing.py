import random
import math
def objective(x):
    return x * x
def simulated_annealing():
    current = random.uniform(-10, 10)
    temperature = 100
    cooling_rate = 0.95
    min_temperature = 0.01
    best = current
    iterations = 0
    while temperature > min_temperature:
        new = current + random.uniform(-1, 1)
        difference = objective(new) - objective(current)
        if difference < 0:
            current = new
        else:
            probability = math.exp(-difference / temperature)
            if random.random() < probability:
                current = new
        if objective(current) < objective(best):
            best = current
        temperature *= cooling_rate
        iterations += 1
    print("Number of Iterations:", iterations)
    print("Best Solution:", round(best, 4))
    print("Minimum Value:", round(objective(best), 4))
simulated_annealing()
