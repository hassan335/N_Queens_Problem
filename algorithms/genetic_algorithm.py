


import random


class GeneticAlgorithm:
    @staticmethod
    def solve(n, population_size=200, generations=2000, mutation_rate=0.05, crossover_rate=0.7):
        # Function to count conflicts in a board configuration
        # Conflicts occur when two queens are in the same row, column, or diagonal
        def count_conflicts(board):
            conflicts = 0
            for i in range(n):  # Iterate through all queens
                for j in range(i + 1, n):  # Compare each queen with others
                    if board[i] == board[j] or abs(board[i] - board[j]) == j - i:
                        conflicts += 1
            return conflicts

        # Function to perform crossover between two parent boards
        # Produces two child boards by combining parts of the parents
        def crossover(parent1, parent2):
            # Choose a random crossover point
            point = random.randint(1, n - 1)
            if random.random() < crossover_rate:  # Perform crossover based on probability
                child1 = parent1[:point] + parent2[point:]  # Combine parts from both parents
                child2 = parent2[:point] + parent1[point:]
            else:
                child1, child2 = parent1, parent2  # No crossover, children are same as parents
            return child1, child2

        # Function to mutate a board
        # Changes a random queen's position with a small probability
        def mutate(board):
            if random.random() < mutation_rate:  # Perform mutation based on probability
                idx = random.randint(0, n - 1)  # Choose a random index
                board[idx] = random.randint(0, n - 1)  # Place queen in a new random position

        # Core genetic algorithm function
        def genetic_algorithm():
            iterations = 0  # Keep track of the number of generations
            # Initialize population with random board configurations
            population = [[random.randint(0, n - 1) for _ in range(n)] for _ in range(population_size)]
            for generation in range(generations):  # Loop through a fixed number of generations
                iterations += 1
                # Sort population based on the number of conflicts (fitness)
                population = sorted(population, key=lambda board: count_conflicts(board))
                # If the best board has no conflicts, return it as the solution
                if count_conflicts(population[0]) == 0:
                    return [population[0]], iterations

                # Select the top half of the population for the next generation
                next_population = population[:population_size // 2]
                # Fill the rest of the next population using crossover and mutation
                while len(next_population) < population_size:
                    parent1, parent2 = random.choices(next_population, k=2)  # Select two parents
                    child1, child2 = crossover(parent1, parent2)  # Perform crossover
                    mutate(child1)  # Apply mutation to the first child
                    mutate(child2)  # Apply mutation to the second child
                    next_population.extend([child1, child2])  # Add children to the next population

                population = next_population  # Update population for the next generation

            return [], iterations  # Return empty if no solution is found within the generations

        # Run the genetic algorithm and collect solutions and iteration count
        solutions, iterations = genetic_algorithm()
        # Calculate the percentage of the search space explored
        search_space_explored = (iterations / generations) * 100
        # Return the solutions, the number of iterations, and the search space explored
        return solutions, iterations, search_space_explored
