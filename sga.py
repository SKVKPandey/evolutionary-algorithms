import random

# Function to optimize
def fitness_function(x):
    return x**2

# Genetic Algorithm parameters
population_size = 50
num_generations = 100
mutation_rate = 0.1

# Initialize the population
population = [random.uniform(-10, 10) for _ in range(population_size)]

# Main loop
for generation in range(num_generations):
    # Evaluate fitness for each individual
    fitness_values = [fitness_function(individual) for individual in population]
    
    # Select parents based on fitness (tournament selection)
    parents = []
    for _ in range(population_size):
        candidate_indices = random.sample(range(population_size), 2)
        selected_index = max(candidate_indices, key=lambda i: fitness_values[i])
        parents.append(population[selected_index])
    
    # Create offspring through crossover and mutation
    offspring = []
    for parent in parents:
        if random.random() < mutation_rate:
            offspring.append(parent + random.uniform(-1, 1))
        else:
            other_parent = random.choice(parents)
            offspring.append((parent + other_parent) / 2)
    
    # Replace the old population with the new offspring
    population = offspring
    
    # Display the best solution in this generation
    best_index = max(range(population_size), key=lambda i: fitness_values[i])
    best_solution = population[best_index]
    best_fitness = fitness_values[best_index]
    print(f"Generation {generation+1}: Best solution = {best_solution}, Best fitness = {best_fitness}")

# Final result
final_best_index = max(range(population_size), key=lambda i: fitness_values[i])
final_best_solution = population[final_best_index]
final_best_fitness = fitness_values[final_best_index]
print("\nFinal result:")
print(f"Best solution = {final_best_solution}, Best fitness = {final_best_fitness}")
