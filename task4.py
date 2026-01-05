def print_grid(grid):
    """Prints the Sudoku grid in a readable format."""
    for row in grid:
        print(" ".join(str(num) if num != 0 else "." for num in row))

def is_safe(grid, row, col, num):
    """Check if it's safe to place 'num' in the given row and column."""
    # Check row
    if num in grid[row]:
        return False
    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False
    # Check 3x3 subgrid
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if grid[start_row + i][start_col + j] == num:
                return False
    return True

def solve_sudoku(grid):
    """Solves the Sudoku puzzle using backtracking."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:  # Empty cell
                for num in range(1, 10):
                    if is_safe(grid, row, col, num):
                        grid[row][col] = num
                        if solve_sudoku(grid):
                            return True
                        grid[row][col] = 0  # Backtrack
                return False  # Trigger backtracking
    return True  # Puzzle solved

# Take Sudoku input from user
sudoku_grid = []
print("Enter your Sudoku puzzle row by row (use 0 for empty cells):")
for i in range(9):
    while True:
        row_input = input(f"Row {i + 1} (9 numbers separated by space): ")
        row = row_input.strip().split()
        if len(row) == 9 and all(num.isdigit() and 0 <= int(num) <= 9 for num in row):
            sudoku_grid.append([int(num) for num in row])
            break
        else:
            print("Invalid input! Please enter exactly 9 numbers between 0-9.")

print("\nSudoku Puzzle:")
print_grid(sudoku_grid)

if solve_sudoku(sudoku_grid):
    print("\nSolved Sudoku:")
    print_grid(sudoku_grid)
else:
    print("No solution exists")
