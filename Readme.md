# N-Queens Solver

This project contains a Python program to solve the N-Queens problem using various algorithms. The solution also visualizes the results and provides performance metrics for each algorithm.

---

## **Features**

- **Supported Algorithms:**
  - Backtracking
  - Simulated Annealing
  - Branch and Bound
  - Genetic Algorithm
  - AC-3 Constraint Solver
  - MV3 (Enhanced Branch and Bound with Heuristics)

- **Performance Metrics:**
  - Execution Time
  - Search Space Explored
  - Memory Usage
  - Solutions Found

- **Visualization:**
  - Solutions are displayed on a GUI with a scrollable chessboard layout.

---

## **Prerequisites**

Before running the program, ensure the following dependencies are installed:

- Python 3.x
- Required libraries:
  ```bash
  pip install tkinter
  ```

---

## **Project Structure**

```plaintext
project/
├── algorithms/
│   ├── backtracking.py           # Backtracking algorithm
│   ├── simulated_annealing.py    # Simulated Annealing algorithm
│   ├── branch_and_bound.py       # Branch and Bound algorithm
│   ├── genetic_algorithm.py      # Genetic Algorithm
│   ├── ac3_solver.py             # AC-3 Constraint Solver
│   ├── mv3.py                    # MV3 algorithm
├── utils/
│   ├── common.py                 # Helper function to fetch board size
├── main.py                       # Main script
└── README.md                     # Documentation
```

---

## **How to Run**

   ```

1. Run the main script:
   ```bash
   python main.py
   ```

3. Enter the board size (N) when prompted.

---

## **Algorithms Overview**

### **1. Backtracking**
A brute-force recursive solution that places queens one at a time and backtracks when conflicts arise.

### **2. Simulated Annealing**
A probabilistic technique inspired by the annealing process in metallurgy, focusing on finding approximate solutions efficiently.

### **3. Branch and Bound**
A systematic way of solving optimization problems by pruning unpromising branches based on global bounds.

### **4. Genetic Algorithm**
An evolutionary algorithm that uses crossover, mutation, and selection to find solutions.

### **5. AC-3 Solver**
Uses Arc Consistency-3 (AC-3) to reduce domains of variables before searching for solutions.

### **6. MV3**
An advanced version of Branch and Bound that incorporates heuristics for efficient pruning and exploration.

---

## **Performance Metrics**

| Metric                | Description                                             |
|-----------------------|---------------------------------------------------------|
| **Execution Time**    | Time taken by the algorithm to find solutions.          |
| **Search Space**      | Percentage of the total state space explored.           |
| **Memory Usage**      | Peak memory usage during the algorithm's execution.     |
| **Solutions Found**   | Number of valid solutions identified by the algorithm.  |

---

## **Visualization**

- The program uses `tkinter` to display solutions in a graphical chessboard format.
- Multiple solutions are displayed in a scrollable and organized layout.

---

## **Future Work**

- Adding more advanced algorithms.
- Optimizing existing algorithms for larger board sizes.

---

## **License**


---

## **Acknowledgments**

This project was inspired by various algorithmic approaches to solving the N-Queens problem. Special thanks to the open-source community for providing valuable resources.
