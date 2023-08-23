import numpy as np

# Parameters
num_cities = 10
num_ants = 20
num_iterations = 100
alpha = 1.0  # Pheromone importance
beta = 2.0   # Heuristic importance
evaporation_rate = 0.5

# Distance matrix (example)
distances = np.random.rand(num_cities, num_cities)

# Initialize pheromone levels
pheromones = np.ones((num_cities, num_cities))

# Main loop
for iteration in range(num_iterations):
    ant_routes = []

    # Construct solutions for each ant
    for ant in range(num_ants):
        current_city = np.random.randint(num_cities)
        visited_cities = [current_city]
        while len(visited_cities) < num_cities:
            # Calculate selection probabilities
            unvisited_cities = list(set(range(num_cities)) - set(visited_cities))
            probabilities = [(pheromones[current_city][next_city] ** alpha) * (1.0 / distances[current_city][next_city] ** beta) for next_city in unvisited_cities]
            probabilities = np.array(probabilities) / np.sum(probabilities)

            # Choose next city based on probabilities
            next_city = np.random.choice(unvisited_cities, p=probabilities)
            visited_cities.append(next_city)
            current_city = next_city

        # Add the return to starting city to complete the route
        visited_cities.append(visited_cities[0])
        ant_routes.append(visited_cities)

    # Update pheromone levels
    pheromones *= evaporation_rate

    for ant_route in ant_routes:
        for i in range(num_cities - 1):
            city_a, city_b = ant_route[i], ant_route[i + 1]
            pheromones[city_a][city_b] += 1.0 / distances[city_a][city_b]
            pheromones[city_b][city_a] = pheromones[city_a][city_b]

    # Display best route length in this iteration
    best_route_length = min([sum(distances[ant_route[i]][ant_route[i + 1]] for i in range(num_cities)) for ant_route in ant_routes])
    print(f"Iteration {iteration + 1}: Best route length = {best_route_length}")

# Find the best route
best_route = min(ant_routes, key=lambda route: sum(distances[route[i]][route[i + 1]] for i in range(num_cities)))
print("\nBest route:", best_route)
