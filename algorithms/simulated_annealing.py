
import random
import math


class SimulatedAnnealing:
    @staticmethod
    def solve(n, max_iterations=2000, initial_temp=1000, temp_decay=0.99):
        # Function to calculate the number of conflicts in the current solution
        # Conflicts occur if two queens are in the same row, column, or diagonal
        def calculate_cost(solution):
            conflicts = 0
            for i in range(len(solution)):  # Iterate through all queens
                for j in range(i + 1, len(solution)):  # Compare each queen with others
                    if solution[i] == solution[j] or abs(solution[i] - solution[j]) == abs(i - j):
                        conflicts += 1
            return conflicts

        # Function to generate a neighbor solution by changing the position of a random queen
        def generate_neighbor(solution):
            neighbor = solution[:]  # Copy the current solution
            col = random.randint(0, n - 1)  # Randomly select a column
            row = random.randint(0, n - 1)  # Randomly select a new row for that column
            neighbor[col] = row  # Update the position of the queen
            return neighbor

        # Initialize the current solution with a random board configuration
        current_solution = [random.randint(0, n - 1) for _ in range(n)]
        current_cost = calculate_cost(current_solution)  # Calculate its initial cost (conflicts)

        # Keep track of the best solution and its cost
        best_solution = current_solution
        best_cost = current_cost

        # Set the initial temperature and initialize iteration counter
        temp = initial_temp
        iterations = 0
        visited_states = set()  # To track unique states visited

        # Start the simulated annealing process
        for iteration in range(max_iterations):
            iterations += 1
            if temp <= 0:  # Stop if the temperature reaches zero
                break

            # Add the current solution to the visited states set
            visited_states.add(tuple(current_solution))

            # Generate a neighbor solution and calculate its cost
            neighbor = generate_neighbor(current_solution)
            neighbor_cost = calculate_cost(neighbor)

            # Accept the neighbor solution if it is better or probabilistically worse
            if neighbor_cost < current_cost or random.random() < math.exp((current_cost - neighbor_cost) / temp):
                current_solution = neighbor  # Move to the neighbor solution
                current_cost = neighbor_cost  # Update the current cost

                # Update the best solution if the neighbor is the best found so far
                if current_cost < best_cost:
                    best_solution = current_solution
                    best_cost = current_cost

            # Decrease the temperature using the decay factor
            temp *= temp_decay

        # Calculate the percentage of the search space explored
        total_possible_states = n ** n  # Total possible configurations for n-queens
        search_space_explored = (len(visited_states) / total_possible_states) * 100

        # If a solution with zero conflicts is found, return it along with stats
        if best_cost == 0:
            return [best_solution], iterations, search_space_explored
        else:  # If no valid solution is found, return an empty result
            return [], iterations, search_space_explored
