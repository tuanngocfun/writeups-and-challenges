# Sudoku Validator

## Description

This project validates a given 9x9 Sudoku board to ensure it adheres to the standard Sudoku rules. The program checks if the board is correctly filled, ensuring no duplicate numbers appear in any row, column, or 3x3 sub-box.

## Features

- **Validates a Sudoku board for correctness.**
- **Supports incomplete boards with empty cells (denoted by `'.'`).**
- **Provides detailed steps for installation, usage, and understanding the algorithm.**

## Instructions

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/your-username/sudoku-validator.git
   cd sudoku-validator
   ```

2. **Install dependencies:**
   This project does not require additional libraries, but if packaged with a `requirements.txt`, use the following command:

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the program:**
   Ensure you have Python 3 installed, then execute the script.

   ```bash
   python sudoku_validator.py
   ```

### Usage

1. **Input Format**

   - A 9x9 Sudoku board represented as a 2D array of characters.
   - Digits `'1'` to `'9'` represent filled cells.
   - The character `'.'` represents empty cells.

   **Example:**

   ```python
   board = [
       ["5","3",".",".","7",".",".",".","."],
       ["6",".",".","1","9","5",".",".","."],
       [".","9","8",".",".",".",".","6","."],
       ["8",".",".",".","6",".",".",".","3"],
       ["4",".",".","8",".","3",".",".","1"],
       ["7",".",".",".","2",".",".",".","6"],
       [".","6",".",".",".",".","2","8","."],
       [".",".",".","4","1","9",".",".","5"],
       [".",".",".",".","8",".",".","7","9"]
   ]
   ```

2. **Output Format**

   - `True`: The board is valid.
   - `False`: The board is invalid.

3. **Example Execution**

   ```python
   from sudoku_validator import isValidSudoku

   result = isValidSudoku(board)
   print(result)  # Output: True or False
   ```

### Algorithm Explanation

#### Objective

Validate that a 9x9 Sudoku board satisfies the following constraints:

1. Each row contains digits `'1-9'` without repetition.
2. Each column contains digits `'1-9'` without repetition.
3. Each of the nine 3x3 sub-boxes contains digits `'1-9'` without repetition.

#### Steps

1. **Create Tracking Structures:**
   Use hash sets to track seen digits for:

   - Each row (`rows` array).
   - Each column (`cols` array).
   - Each 3x3 sub-box (`boxes` array).

2. **Iterate Through the Board:**
   For each cell at position `(r, c)`:

   - Skip the cell if it is `'.'` (empty).
   - Check if the digit already exists in the corresponding row, column, or sub-box.
     - If it does, return `False` (invalid board).
   - Otherwise, add the digit to the respective row, column, and sub-box set.

3. **Calculate Sub-box Index:**
   Use the formula `(r // 3) * 3 + (c // 3)` to determine the index of the 3x3 sub-box.

4. **Validation Complete:**
   If no duplicates are found, return `True` (valid board).

#### Sub-box Index Formula Details

The formula `(r // 3) * 3 + (c // 3)` calculates the sub-box index in a 1D numbering system (from 0 to 8).

##### Row Group Calculation: `(r // 3)`

- `r // 3` divides the row index `r` into groups, but the value itself is just the group number (0, 1, or 2). This doesn't directly correspond to the sub-box index yet; it must be multiplied by 3 in the formula to align with the sub-box row groups.

  - Rows 0, 1, 2 contribute 0 (top row offset: `0 * 3`).
  - Rows 3, 4, 5 contribute 3 (middle row offset: `1 * 3`).
  - Rows 6, 7, 8 contribute 6 (bottom row offset: `2 * 3`).

##### Column Group Calculation: `(c // 3)`

- `c // 3` calculates the group of columns (0, 1, or 2).
- This directly corresponds to the sub-box position within the row group.

##### Final Sub-box Index:

Combine row and column contributions:

- Sub-box index = `(r // 3) * 3 + (c // 3)`.

##### Examples to Illustrate:

- **Cell at (4, 7):**
  - Row group: `r = 4` → `r // 3 = 1` (middle row group). Contribution to sub-box index: `1 * 3 = 3`.
  - Column group: `c = 7` → `c // 3 = 2` (right column group). Contribution to sub-box index: `2`.
  - Sub-box index: `3 + 2 = 5`.

- **Cell at (6, 1):**
  - Row group: `r = 6` → `r // 3 = 2` (bottom row group). Contribution to sub-box index: `2 * 3 = 6`.
  - Column group: `c = 1` → `c // 3 = 0` (left column group). Contribution to sub-box index: `0`.
  - Sub-box index: `6 + 0 = 6`.

#### Python Code

```python
def isValidSudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val == ".":
                continue

            # Check the row
            if val in rows[r]:
                return False
            rows[r].add(val)

            # Check the column
            if val in cols[c]:
                return False
            cols[c].add(val)

            # Check the 3x3 sub-box
            box_idx = (r // 3) * 3 + (c // 3)
            if val in boxes[box_idx]:
                return False
            boxes[box_idx].add(val)

    return True
```

### Complexity Analysis

- **Time Complexity:** `O(1)` because the board size is fixed at 9x9.
- **Space Complexity:** `O(1)` due to constant additional space for hash sets.

## Testing

To test the program:

1. Run the provided test cases:

   ```bash
   python -m unittest test_sudoku_validator.py
   ```

2. Add your own test cases in `test_sudoku_validator.py`:

   ```python
   import unittest
   from sudoku_validator import isValidSudoku

   class TestSudokuValidator(unittest.TestCase):
       def test_valid_board(self):
           board = [
               ["5","3",".",".","7",".",".",".","."],
               ["6",".",".","1","9","5",".",".","."],
               [".","9","8",".",".",".",".","6","."],
               ["8",".",".",".","6",".",".",".","3"],
               ["4",".",".","8",".","3",".",".","1"],
               ["7",".",".",".","2",".",".",".","6"],
               [".","6",".",".",".",".","2","8","."],
               [".",".",".","4","1","9",".",".","5"],
               [".",".",".",".","8",".",".","7","9"]
           ]
           self.assertTrue(isValidSudoku(board))

       def test_invalid_board(self):
           board = [
               ["8","3",".",".","7",".",".",".","."],
               ["6",".",".","1","9","5",".",".","."],
               [".","9","8",".",".",".",".","6","."],
               ["8",".",".",".","6",".",".",".","3"],
               ["4",".",".","8",".","3",".",".","1"],
               ["7",".",".",".","2",".",".",".","6"],
               [".","6",".",".",".",".","2","8","."],
               [".",".",".","4","1","9",".",".","5"],
               [".",".",".",".","8",".",".","7","9"]
           ]
           self.assertFalse(isValidSudoku(board))

   if __name__ == "__main__":
       unittest.main()
   ```

