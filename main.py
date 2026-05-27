


import gc
import tracemalloc
import time
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
# from tabulate import tabulate
from utils.common import get_matrix_size  # Import function to get the size of the N-Queens board
from algorithms.backtracking import Backtracking  # Import Backtracking algorithm
from algorithms.simulated_annealing import SimulatedAnnealing  # Import Simulated Annealing algorithm
from algorithms.branch_and_bound import BranchAndBound  # Import Branch and Bound algorithm
from algorithms.genetic_algorithm import GeneticAlgorithm  # Import Genetic Algorithm
from algorithms.ac3_solver import NQueensSolverAC3  # Import AC-3 algorithm
from algorithms.mv3 import MV3  # Import MV3 algorithm


class NQueensSolver:
    """
    A class to solve the N-Queens problem using various algorithms and display the results.
    """
    def __init__(self, n):
        """
        Initialize the solver with the board size.

        Args:
            n (int): Size of the N-Queens board (number of queens).
        """
        self.n = n  # Store the board size
        self.results = []  # List to store results of each algorithm

    def run_algorithm(self, algorithm_name, algorithm_class):
        """
        Run a specific algorithm and record its performance metrics.

        Args:
            algorithm_name (str): Name of the algorithm being executed.
            algorithm_class (class): Class implementing the algorithm.
        """
        print(f"\nRunning {algorithm_name} Algorithm...")
        # Disable garbage collection to improve performance during execution
        gc.disable()
        # Start memory tracking
        tracemalloc.start()
        # Record start time for execution
        start_time = time.time()
        # Solve the N-Queens problem using the algorithm
        solutions, iterations, search_space_explored = algorithm_class.solve(self.n)
        # Calculate total execution time
        execution_time = time.time() - start_time
        # Get current and peak memory usage during execution
        current, peak = tracemalloc.get_traced_memory()
        memory_usage = peak / 1024 / 1024  # Convert memory usage to MB
        # Stop memory tracking and re-enable garbage collection
        tracemalloc.stop()
        gc.enable()

        # Print performance metrics
        print(f"Execution Time: {execution_time:.6f} seconds")
        print(f"Iterations: {iterations}")
        print(f"Search Space Explored: {search_space_explored:.6f}%")
        print(f"Memory Usage: {memory_usage:.2f} MB")
        print(f"Solutions Found: {len(solutions)}")

        # Append results to the table for display later
        self.results.append([
            algorithm_name,
            f"{execution_time:.6f} seconds",
            iterations,
            f"{search_space_explored:.6f}%",
            f"{memory_usage:.2f} MB",
            len(solutions),
        ])

        # Visualize solutions if any are found
        if solutions:
            self.visualize_solutions(algorithm_name, solutions)

    def run(self):
      
       # Execute all the defined algorithms and display their results.
       
        # List of algorithms to execute, with their respective classes
        algorithms = [
            ("Backtracking", Backtracking),
            ("Simulated Annealing", SimulatedAnnealing),
            ("Branch and Bound", BranchAndBound),
            ("Genetic Algorithm", GeneticAlgorithm),
            ("AC-3", NQueensSolverAC3),
            ("MV3", MV3),  # Add MV3 here
        ]

        # Run each algorithm
        for name, algo_class in algorithms:
            self.run_algorithm(name, algo_class)

        # Display the results table summarizing performance
        self.display_results_table()

    def visualize_solutions(self, algorithm_name, solutions):
       
       # Visualize the solutions of the N-Queens problem using a GUI.

        
        
        # Ensure solutions are in the correct format
        if not isinstance(solutions, list) or not solutions:
            print(f"No valid solutions found for {algorithm_name}")
            return

        # Access the size of the board from the first solution
        n = len(solutions[0])
        cell_size = 50  # Size of each cell in the chessboard
        separation_gap = 20  # Gap between displayed solutions
        max_display_solutions = 20  # Maximum number of solutions to display

        # Limit the number of displayed solutions
        if len(solutions) > max_display_solutions:
            solutions = solutions[:max_display_solutions]

        # Create a new GUI window
        window = tk.Tk()
        window.title(f"N-Queens Solutions - {algorithm_name}")
        window.state('zoomed')  # Maximize the window

        # Create a scrollable container for solutions
        container = ttk.Frame(window)
        container.pack(fill="both", expand=True)
        canvas = tk.Canvas(container)
        scrollbar_y = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollbar_x = ttk.Scrollbar(container, orient="horizontal", command=canvas.xview)
        scrollable_frame = ttk.Frame(canvas)
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")

        # Display solutions in a grid format
        max_columns = 4
        current_row = 0
        current_column = 0
        for idx, solution in enumerate(solutions):
            if current_column >= max_columns:
                current_column = 0
                current_row += 1

            # Create a frame for each solution
            frame = ttk.Frame(scrollable_frame, height=n * cell_size, width=n * cell_size)
            frame.grid(row=current_row, column=current_column, padx=separation_gap, pady=separation_gap, sticky="nw")
            frame.pack_propagate(False)

            # Draw chessboard and queens on a canvas
            solution_canvas = tk.Canvas(frame, width=n * cell_size, height=n * cell_size)
            solution_canvas.pack()
            for row in range(n):
                for col in range(n):
                    color = "white" if (row + col) % 2 == 0 else "gray"
                    x1, y1 = col * cell_size, row * cell_size
                    x2, y2 = x1 + cell_size, y1 + cell_size
                    solution_canvas.create_rectangle(x1, y1, x2, y2, fill=color)
            for row, col in enumerate(solution):
                x1, y1 = col * cell_size, row * cell_size
                x2, y2 = x1 + cell_size, y1 + cell_size
                solution_canvas.create_oval(x1 + 5, y1 + 5, x2 - 5, y2 - 5, fill="red")
            current_column += 1

        # Start the GUI event loop
        window.mainloop()

    def display_results_table(self):
       
    #    Print the results of all algorithms in a tabular format.
    
        # headers = ["Algorithm", "Execution Time", "Iterations", "Search Space Explored", "Memory Usage", "Solutions Found"]
        # print(f"{headers[0]:<20} {headers[1]:<20} {headers[2]:<15} {headers[3]:<25} {headers[4]:<15} {headers[5]:<15}")
        # for row in self.results:
        #     print(f"{row[0]:<20} {row[1]:<20} {row[2]:<15} {row[3]:<25} {row[4]:<15} {row[5]:<15}")

        headers = ["Algorithm", "Execution Time", "Search Space Explored", "Memory Usage", "Solutions Found"]
        print(f"{headers[0]:<20} {headers[1]:<20} {headers[2]:<25} {headers[3]:<15} {headers[4]:<15}")
        for row in self.results:
            print(f"{row[0]:<20} {row[1]:<20} {row[3]:<25} {row[4]:<15} {row[5]:<15}")





if __name__ == "__main__":
    # Get the board size from user input or configuration
    n = get_matrix_size()
    # Create the solver object and run the algorithms
    solver = NQueensSolver(n)
    solver.run()

