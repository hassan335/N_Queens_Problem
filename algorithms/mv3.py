


import math
import heapq

class MV3:
    @staticmethod
    def solve(n):
        iterations = 0
        global_bound = float("inf")  # Global bound for the best solution cost
        best_solution = None

        def is_safe(board, row, col):
            
            # Check if placing a queen at (row, col) is safe.
            
            for i in range(row):
                if board[i] == col or abs(board[i] - col) == row - i:
                    return False
            return True

        def calculate_lower_bound(board, row):
          
           # Calculate the lower bound (minimum possible conflicts) for a branch.
            
            conflicts = 0
            for i in range(row):
                for j in range(i + 1, row):
                    if board[i] == board[j] or abs(board[i] - board[j]) == abs(i - j):
                        conflicts += 1
            return conflicts

        def backtrack(board, row, current_cost):
            nonlocal iterations, global_bound, best_solution
            iterations += 1

            # Prune branches that exceed the global bound
            if current_cost >= global_bound:
                return

            # If all queens are placed, update the global bound
            if row == n:
                if current_cost < global_bound:
                    global_bound = current_cost
                    best_solution = board[:]
                return

            # Use a priority queue to prioritize columns based on heuristic
            heap = []
            for col in range(n):
                if is_safe(board, row, col):
                    heuristic = calculate_heuristic(board, row, col)
                    heapq.heappush(heap, (heuristic, col))

            while heap:
                _, col = heapq.heappop(heap)
                board[row] = col
                new_cost = current_cost + calculate_lower_bound(board, row + 1)
                backtrack(board, row + 1, new_cost)
                board[row] = -1  # Reset the board

        def calculate_heuristic(board, row, col):
            
           # Heuristic: Minimize conflicts and guide the search.
            
            conflicts = 0
            for i in range(row):
                if board[i] == col or abs(board[i] - col) == abs(i - row):
                    conflicts += 1
            return conflicts

        # Initialize board and start backtracking
        board = [-1] * n
        backtrack(board, 0, 0)

        total_possible_states = math.factorial(n)
        search_space_explored = (iterations / total_possible_states) * 100

        return [best_solution], iterations, search_space_explored

