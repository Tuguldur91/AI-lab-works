import random
import math

# Representing the cities and distances
graph = {
    'Ulaanbaatar': {'Erdenet': 231, 'Darkhan': 142, 'Choibalsan': 198, 'Mörön': 96, 'Khovd': 199, 'Ölgii': 218, 'Bayankhongor': 210, 'Dalanzadgad': 140, 'Altai': 297},
    'Erdenet': {'Ulaanbaatar': 231, 'Darkhan': 290, 'Choibalsan': 185, 'Mörön': 253, 'Khovd': 262, 'Ölgii': 242, 'Bayankhongor': 264, 'Dalanzadgad': 246, 'Altai': 186},
    # Add the rest of the cities and distances...
}

# Cost function to calculate the total distance of a path
def calculate_cost(path):
    cost = 0
    for i in range(len(path) - 1):
        cost += graph[path[i]].get(path[i + 1], float('inf'))
    cost += graph[path[-1]].get(path[0], float('inf'))  # To return to the starting city
    return cost

# Hill Climbing Algorithm
def hill_climbing():
    # Initial random path
    cities = list(graph.keys())
    current_path = random.sample(cities, len(cities))
    current_cost = calculate_cost(current_path)

    while True:
        neighbors = []
        for i in range(len(current_path)):
            for j in range(i + 1, len(current_path)):
                neighbor = current_path[:]
                neighbor[i], neighbor[j] = neighbor[j], neighbor[i]  # Swap two cities
                neighbors.append(neighbor)

        # Find the best neighbor
        best_neighbor = min(neighbors, key=calculate_cost)
        best_cost = calculate_cost(best_neighbor)

        if best_cost < current_cost:
            current_path, current_cost = best_neighbor, best_cost
        else:
            break  # No improvement, local optimum reached

    return current_path, current_cost

# Simulated Annealing Algorithm
def simulated_annealing():
    # Initial random path
    cities = list(graph.keys())
    current_path = random.sample(cities, len(cities))
    current_cost = calculate_cost(current_path)

    # Initial temperature and cooling rate
    temperature = 1000
    cooling_rate = 0.995

    while temperature > 1:
        # Create a new neighbor by swapping two cities
        new_path = current_path[:]
        i, j = random.sample(range(len(new_path)), 2)
        new_path[i], new_path[j] = new_path[j], new_path[i]

        new_cost = calculate_cost(new_path)
        cost_difference = new_cost - current_cost

        # Decide whether to accept the new solution
        if cost_difference < 0 or random.random() < math.exp(-cost_difference / temperature):
            current_path, current_cost = new_path, new_cost

        # Decrease the temperature
        temperature *= cooling_rate

    return current_path, current_cost

# Run both algorithms and compare results
hill_climbing_result = hill_climbing()
simulated_annealing_result = simulated_annealing()

print("Hill Climbing Path:", hill_climbing_result[0])
print("Hill Climbing Cost:", hill_climbing_result[1])
print("Simulated Annealing Path:", simulated_annealing_result[0])
print("Simulated Annealing Cost:", simulated_annealing_result[1])
