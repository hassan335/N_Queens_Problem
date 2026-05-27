def get_matrix_size():
    while True:
        try:
            n = int(input("Enter the size of the matrix (n >= 4): "))
            if n < 4:
                print("Matrix size must be at least 4.")
                continue
            return n
        except ValueError:
            print("Invalid input. Please enter an integer.")


def print_board(solution):
    if not solution or len(solution) == 0:
        print("No solution found.")
        return

    board = [['.' for _ in range(len(solution))] for _ in range(len(solution))]
    for i, col in enumerate(solution):
        board[i][col] = 'Q'
    for row in board:
        print(" ".join(row))
    print()
