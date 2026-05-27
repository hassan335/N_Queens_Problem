


import math
from heapq import heappush, heappop

class BranchAndBound:
    @staticmethod
    def solve(n):
        def calculate_bound(board, row, col_conflicts, diag1_conflicts, diag2_conflicts):
            #Optimized bound calculation using conflict counters."""
            conflicts = 0
            for i in range(row):
                col = board[i]
                # Count conflicts for current row placement
                if col_conflicts[col] > 1 or diag1_conflicts[col - i + n] > 1 or diag2_conflicts[col + i] > 1:
                    conflicts += 1
            return conflicts

        def is_feasible(board, row, col, col_conflicts, diag1_conflicts, diag2_conflicts):
            #Check if placing a queen is feasible.
            if col_conflicts[col] > 0 or diag1_conflicts[col - row + n] > 0 or diag2_conflicts[col + row] > 0:
                return False
            return True

        # Priority queue (min-heap)
        pq = []
        heappush(pq, (0, 0, [-1] * n, [0] * n, [0] * (2 * n), [0] * (2 * n)))  # (bound, row, board, col_conflicts, diag1_conflicts, diag2_conflicts)
        
        solutions = []
        iterations = 0

        while pq:
            bound, row, board, col_conflicts, diag1_conflicts, diag2_conflicts = heappop(pq)
            iterations += 1

            # If all rows are filled, we've found a solution
            if row == n:
                solutions.append(board[:])
                continue

            # Explore feasible positions in the current row
            for col in range(n):
                if is_feasible(board, row, col, col_conflicts, diag1_conflicts, diag2_conflicts):
                    # Update board and conflict trackers
                    board[row] = col
                    col_conflicts[col] += 1
                    diag1_conflicts[col - row + n] += 1
                    diag2_conflicts[col + row] += 1
                    
                    # Calculate bound for the next row
                    new_bound = calculate_bound(board, row + 1, col_conflicts, diag1_conflicts, diag2_conflicts)
                    
                    # Add state to priority queue
                    heappush(pq, (new_bound, row + 1, board[:], col_conflicts[:], diag1_conflicts[:], diag2_conflicts[:]))
                    
                    # Backtrack (undo updates)
                    col_conflicts[col] -= 1
                    diag1_conflicts[col - row + n] -= 1
                    diag2_conflicts[col + row] -= 1
                    board[row] = -1  # Reset the current row

        total_states = math.factorial(n)
        explored_percentage = (iterations / total_states) * 100
        return solutions, iterations, explored_percentage


