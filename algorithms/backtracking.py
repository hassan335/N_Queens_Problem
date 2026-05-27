


import math

class Backtracking:
    @staticmethod
    def solve(n):
        # Initialize the iteration counter
        iterations = 0

        # Function to check if placing a queen at (row, col) is valid
        def is_valid(board, row, col):
            # Check for column conflicts and diagonal conflicts
            for i in range(row):
                if board[i] == col or board[i] - i == col - row or board[i] + i == col + row:
                    return False
            return True

        # Recursive backtracking function to place queens row by row
        def backtrack(board, row):
            nonlocal iterations  # Access the iterations variable from the enclosing scope
            iterations += 1  # Increment the number of iterations for each call
            if row == n:  # If all rows are filled, a solution is found
                solutions.append(board[:])  # Add a copy of the current board to solutions
                return
            for col in range(n):  # Iterate over all columns in the current row
                if is_valid(board, row, col):  # Check if the current column is a valid position
                    board[row] = col  # Place the queen at (row, col)
                    backtrack(board, row + 1)  # Recur to place queens in the next row
                    board[row] = -1  # Backtrack by resetting the current row

        # List to store all possible solutions
        solutions = []
        # Initialize the board with -1, indicating no queens are placed
        board = [-1] * n
        # Start the backtracking process from the first row
        backtrack(board, 0)

        # Calculate the percentage of the search space explored
        total_possible_states = math.factorial(n)
        search_space_explored = (iterations / total_possible_states) * 100

        # Return the solutions, the number of iterations, and the search space explored
        return solutions, iterations, search_space_explored
