from collections import deque
import math

class NQueensSolverAC3:
    @staticmethod
    def solve(n):
        def is_consistent(assignment, row, col):
           
           # Check if placing a queen at (row, col) is consistent with the current assignment.
           
            for r, c in enumerate(assignment):
                if c is not None:  # Only check rows that have been assigned
                    if c == col or abs(row - r) == abs(col - c):
                        return False
            return True

        def revise(domain, x, y):
           
           # Revise the domain of x by removing values inconsistent with y.
           
            revised = False
            for val_x in set(domain[x]):
                if not any(is_consistent([None] * x + [val_x], x, val_y) for val_y in domain[y]):
                    domain[x].remove(val_x)
                    revised = True
            return revised

        def ac3(domain):
          
          #  Apply the AC-3 algorithm to enforce arc consistency.
          
            queue = deque((x, y) for x in range(n) for y in range(n) if x != y)
            while queue:
                x, y = queue.popleft()
                if revise(domain, x, y):
                    if not domain[x]:
                        return False
                    for z in range(n):
                        if z != x and z != y:
                            queue.append((z, x))
            return True

        # Initialize the domain: each row can have a queen in any column
        domain = {i: list(range(n)) for i in range(n)}
        solutions = []
        iterations = 0
        search_space_explored = 0

        def backtrack(assignment, row):
          
          #  Backtracking function to find all solutions using the revised domain.
          
            nonlocal iterations, search_space_explored
            if row == n:
                solutions.append(assignment[:])
                return True
            for col in domain[row]:
                if is_consistent(assignment, row, col):
                    assignment[row] = col
                    iterations += 1
                    backtrack(assignment, row + 1)
                    assignment[row] = None
            return False

        # Run AC-3 to enforce arc consistency
        if ac3(domain):
            # Use backtracking to find solutions
            backtrack([None] * n, 0)

        # Calculate the search space explored
        total_search_space = math.factorial(n)
        search_space_explored = (iterations / total_search_space) * 100
        # search_space_explored = (iterations / (n ** 2)) * 100
        return solutions, iterations, search_space_explored
