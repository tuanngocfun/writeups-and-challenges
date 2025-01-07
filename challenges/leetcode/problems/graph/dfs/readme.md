# Transition from Naive Approach to Single-Pass Approach

This README provides detailed steps and instructions for transitioning from the naive approach to the single-pass approach in the **coloring border problem**.

---

## Project Overview

This repository contains two approaches for solving the **coloring border problem**:

1. **Naive Approach** (recursively processes each cell, leading to inefficiencies for large grids).
2. **Single-Pass Approach** (optimized for efficiency and correctness).

The repository includes the following files:

- `naive_approach_coloring_border.py`: Implementation of the naive approach.
- `single_pass_approach_coloring_border.py`: Implementation of the single-pass approach.
- `testing-single-pass-coloring_border.py`: Test cases and benchmarks for the single-pass approach only.
- `testing-naive-vs-single-pass-coloring_border.py`: Comparative test cases for both naive and single-pass approaches (before transition).

---

## Transition Steps

To move from the naive approach to the single-pass approach, follow these steps:

### 1. **Understand the Problem**

- The goal is to color the border of a connected component in a grid starting from a given cell.
- Naive implementation uses recursive DFS, which can be inefficient for large grids.
- Single-pass implementation optimizes the traversal to avoid redundant work and recursion depth issues.

### 2. **Review the Naive Approach**

Check the naive approach implementation in `naive_approach_coloring_border.py`. Key characteristics:

```python
class Solution:
    def colorBorder(self, grid: list[list[int]], r0: int, c0: int, color: int) -> list[list[int]]:
        def dfs(i: int, j: int, startColor: int) -> None:
            if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
                return
            if grid[i][j] != startColor:
                return

            grid[i][j] = -startColor  # Mark visited

            dfs(i + 1, j, startColor)
            dfs(i - 1, j, startColor)
            dfs(i, j + 1, startColor)
            dfs(i, j - 1, startColor)

            if i == 0 or i == len(grid) - 1 or j == 0 or j == len(grid[0]) - 1:
                return

            if (abs(grid[i + 1][j]) == startColor and
                abs(grid[i - 1][j]) == startColor and
                abs(grid[i][j + 1]) == startColor and
                abs(grid[i][j - 1]) == startColor):
                grid[i][j] = startColor

        dfs(r0, c0, grid[r0][c0])
        for i, row in enumerate(grid):
            for j, num in enumerate(row):
                if num < 0:
                    grid[i][j] = color

        return grid
```

Key issues:
- Uses recursion, leading to stack overflow for large grids.
- Inefficient due to redundant operations.

### 3. **Optimize with the Single-Pass Approach**

Refer to `single_pass_approach_coloring_border.py` for the optimized version. Key improvements:

```python
class Solution:
    def colorBorder(self, grid: list[list[int]], r0: int, c0: int, color: int) -> list[list[int]]:
        rows, cols = len(grid), len(grid[0])
        startColor = grid[r0][c0]
        visited = set()
        borders = []

        def isBorder(i, j):
            if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                return True
            if (grid[i + 1][j] != startColor or
                grid[i - 1][j] != startColor or
                grid[i][j + 1] != startColor or
                grid[i][j - 1] != startColor):
                return True
            return False

        stack = [(r0, c0)]
        while stack:
            i, j = stack.pop()
            if (i, j) in visited:
                continue
            visited.add((i, j))

            if isBorder(i, j):
                borders.append((i, j))

            for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < rows and 0 <= nj < cols and (ni, nj) not in visited and grid[ni][nj] == startColor:
                    stack.append((ni, nj))

        for i, j in borders:
            grid[i][j] = color

        return grid
```

Key improvements:
- Uses iterative DFS (stack-based) to avoid recursion limits.
- Processes each cell in a single pass.
- Efficiently identifies and colors borders.

### 4. **Remove Naive Approach Tests**

Update your test scripts to exclude tests for the naive approach. Steps:

1. Remove `naive_approach_coloring_border.py` if no longer needed.
2. Modify the test script to include only `SinglePassApproach`.
3. Ensure benchmarks and validations are aligned with the single-pass implementation.

Example updated test script: `testing-single-pass-coloring_border.py`.

---

## Idea Behind the Single-Pass Approach

The single-pass approach is designed to efficiently color the border of a connected component in a grid using the following ideas:

1. **Iterative DFS**:
   - Instead of using recursion, an explicit stack is used to traverse the grid. This avoids the risk of stack overflow and improves performance for large grids.

   ```python
   stack = [(r0, c0)]
   while stack:
       i, j = stack.pop()
       if (i, j) in visited:
           continue
       visited.add((i, j))
   ```

2. **Boundary Identification**:
   - Each cell is checked to see if it lies on the boundary of the connected component. A cell is considered a boundary if:
     - It is on the edge of the grid.
     - It is adjacent to a cell of a different color.

   ```python
   def isBorder(i, j):
       if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
           return True
       if (grid[i + 1][j] != startColor or
           grid[i - 1][j] != startColor or
           grid[i][j + 1] != startColor or
           grid[i][j - 1] != startColor):
           return True
       return False
   ```

3. **Single Traversal**:
   - The algorithm ensures that each cell is visited only once. Border cells are recorded during traversal, and the grid is updated in a separate step to minimize redundant computations.

   ```python
   stack = [(r0, c0)]
   borders = []
   while stack:
       i, j = stack.pop()
       if (i, j) in visited:
           continue
       visited.add((i, j))
       if isBorder(i, j):
           borders.append((i, j))
       for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
           ni, nj = i + di, j + dj
           if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == startColor and (ni, nj) not in visited:
               stack.append((ni, nj))
   ```

4. **Efficiency**:
   - By marking visited cells and skipping unnecessary checks, the algorithm achieves significant speed improvements compared to the naive recursive approach.

   ```python
   for i, j in borders:
       grid[i][j] = color
   return grid
   ```

---

## Testing

Run the following commands to execute tests:

### Run Tests for Single-Pass Approach
```bash
pytest testing-single-pass-coloring_border.py
```

### Benchmark the Single-Pass Approach
```bash
pytest --benchmark-only testing-single-pass-coloring_border.py
```

---

## Detailed Transition Example

Here is a step-by-step example of transitioning from naive to single-pass approach:

### Step 1: Identify Inefficiencies

- Observe that `test_naive_approach` in the original test script takes significant time for large grids.
- Stack overflow may occur for deeply nested recursive calls in the naive approach.

### Step 2: Implement Single-Pass Approach

- Replace recursion with an iterative DFS using a stack.
- Optimize boundary checks to avoid redundant operations.

### Step 3: Refactor Test Cases

- Remove all references to `NaiveApproach` in the test scripts.
- Focus tests exclusively on `SinglePassApproach`.
- Validate correctness and performance of the single-pass approach for all edge cases.

---

## Repository Structure

```
.
├── naive_approach_coloring_border.py            # Naive approach implementation (optional)
├── single_pass_approach_coloring_border.py      # Optimized single-pass approach implementation
├── testing-single-pass-coloring_border.py       # Test script for single-pass approach only
├── testing-naive-vs-single-pass-coloring_border.py # Original comparative tests (before transition)
└── README.md                                    # This documentation
```

---

## Notes

- Removing the naive approach is optional; you can keep it for educational purposes.
- Ensure all tests pass for the single-pass approach before removing references to the naive implementation.

For additional support, contact the repository maintainer.

