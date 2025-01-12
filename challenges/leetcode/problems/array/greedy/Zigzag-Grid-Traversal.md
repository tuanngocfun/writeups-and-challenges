# Problem Statement

You are given an `m x n` 2D array `grid` of positive integers.

Your task is to traverse `grid` in a zigzag pattern while skipping every alternate cell.

### Zigzag Pattern Traversal:
- Start at the top-left cell (0, 0).
- Move right within a row until the end of the row is reached.
- Drop down to the next row, then traverse left until the beginning of the row is reached.
- Continue alternating between right and left traversal until every row has been traversed.

**Constraints:**
- `2 <= n == grid.length <= 50`
- `2 <= m == grid[i].length <= 50`
- `1 <= grid[i][j] <= 2500`

### Input:
- A 2D grid of size `m x n`.

### Output:
- An array of integers, containing in order the values of the cells visited during the zigzag traversal with skips.

### Examples:
#### Example 1:
Input: `grid = [[1, 2], [3, 4]]`

Output: `[1, 4]`

#### Example 2:
Input: `grid = [[2, 1], [2, 1], [2, 1]]`

Output: `[2, 1, 2]`

#### Example 3:
Input: `grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`

Output: `[1, 3, 5, 7, 9]`

---

# Pseudocode

1. Initialize an empty result list `result`.
2. Define a boolean variable `skip` to track whether to skip the current cell. Initialize it as `False`.
3. Iterate through each row of the grid.
   - If the row index is even, traverse the row from left to right.
   - If the row index is odd, traverse the row from right to left.
4. During traversal, check if `skip` is `False`:
   - If `False`, append the current cell value to `result`.
   - Toggle the `skip` variable (`True` to `False` or `False` to `True`).
5. Return the `result` list after all rows are processed.

---

# Detailed Steps Instructions

### Step 1: Initialize Variables
- Create an empty list `result` to store the traversal output.
- Use a boolean flag `skip` to alternate between skipping and including cells during traversal.

### Step 2: Traverse Rows in Zigzag Order
- Use a loop to iterate through each row of the grid.
  - If the row index (`i`) is even, traverse the row from left to right using a normal loop.
  - If the row index (`i`) is odd, traverse the row from right to left using a reversed loop.

### Step 3: Skip Alternate Cells
- During traversal, check the `skip` flag before adding a cell's value to the `result` list.
  - If `skip` is `False`, append the cell's value to `result`.
  - Toggle the `skip` flag after each cell (i.e., `skip = not skip`).

### Step 4: Return Result
- After completing the zigzag traversal of all rows, return the `result` list as the output.

---

# Code Implementation

```python
def zigzag_traversal_with_skip(grid):
    result = []
    skip = False  # To track whether to skip the current cell

    for i, row in enumerate(grid):
        if i % 2 == 0:  # Even rows are traversed from left to right
            for j in range(len(row)):
                if not skip:
                    result.append(row[j])
                skip = not skip
        else:  # Odd rows are traversed from right to left
            for j in range(len(row) - 1, -1, -1):
                if not skip:
                    result.append(row[j])
                skip = not skip

    return result

# Examples
if __name__ == "__main__":
    # Example 1
    grid1 = [[1, 2], [3, 4]]
    print(zigzag_traversal_with_skip(grid1))  # Output: [1, 4]

    # Example 2
    grid2 = [[2, 1], [2, 1], [2, 1]]
    print(zigzag_traversal_with_skip(grid2))  # Output: [2, 1, 2]

    # Example 3
    grid3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(zigzag_traversal_with_skip(grid3))  # Output: [1, 3, 5, 7, 9]
```

---

# Code Explanation

### Function: `zigzag_traversal_with_skip`
- **Input:** A 2D list `grid`.
- **Output:** A list of integers representing the zigzag traversal with skips.

### Key Points:
1. **Result List:**
   - The `result` list collects the values of visited cells during the traversal.

2. **Skip Flag:**
   - The `skip` flag alternates between `True` and `False` to ensure every alternate cell is skipped.

3. **Row Traversal:**
   - If the row index `i` is even, traverse the row from left to right using `range(len(row))`.
   - If the row index `i` is odd, traverse the row from right to left using `range(len(row) - 1, -1, -1)`.

4. **Adding Values:**
   - A value is added to `result` only if `skip` is `False`.
   - After processing a cell, the `skip` flag is toggled (`skip = not skip`).

5. **Efficiency:**
   - The algorithm iterates through each row and processes each cell once, resulting in O(m * n) time complexity, where `m` is the number of rows and `n` is the number of columns.

### Example Walkthrough:
#### Input: `grid = [[1, 2], [3, 4]]`
1. Initialize `result = []` and `skip = False`.
2. Process row 0 (left to right):
   - Cell (0, 0): Add `1` (skip = False).
   - Cell (0, 1): Skip (skip = True).
3. Process row 1 (right to left):
   - Cell (1, 1): Add `4` (skip = False).
   - Cell (1, 0): Skip (skip = True).
4. Final result: `[1, 4]`.

#### Input: `grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`
1. Initialize `result = []` and `skip = False`.
2. Process row 0 (left to right): Add `1`, skip `2`, add `3`.
3. Process row 1 (right to left): Skip `6`, add `5`, skip `4`.
4. Process row 2 (left to right): Add `7`, skip `8`, add `9`.
5. Final result: `[1, 3, 5, 7, 9]`.

---

