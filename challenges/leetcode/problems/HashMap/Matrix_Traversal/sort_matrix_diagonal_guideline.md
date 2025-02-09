## Problem Statement

You are given an **n x n** square matrix of integers `grid`. Return the matrix such that:

- The **diagonals in the bottom-left triangle** (including the middle diagonal) are sorted in **non-increasing** order.
- The **diagonals in the top-right triangle** are sorted in **non-decreasing** order.

### Example 1:

**Input:**

```plaintext
grid = [[1,7,3],
        [9,8,2],
        [4,5,6]]
```

**Output:**

```plaintext
[[8,2,3],
 [9,6,7],
 [4,5,1]]
```

### Example 2:

**Input:**

```plaintext
grid = [[0,1],
        [1,2]]
```

**Output:**

```plaintext
[[2,1],
 [1,0]]
```

### Constraints:

- `grid.length == grid[i].length == n`
- `1 <= n <= 10`
- `-10^5 <= grid[i][j] <= 10^5`

---

## Problem Analysis

Each diagonal in the matrix can be uniquely identified by `row - col`. The key observations:

1. **Extract the diagonals** using a dictionary where the key is `row - col`.
2. **Sort each diagonal**:
   - If `row - col >= 0`, sort in **descending order** (non-increasing).
   - If `row - col < 0`, sort in **ascending order** (non-decreasing).
3. **Reconstruct the matrix** by placing the sorted values back into the original grid.

Since `n` is at most `10`, a solution with `O(n^2 log n)` complexity is acceptable.

---

## Code Instructions

1. Use a dictionary to store each diagonal separately.
2. Iterate through the matrix and insert elements into the dictionary based on their `row - col` value.
3. Sort the diagonals accordingly.
4. Iterate through the matrix again, replacing values with the sorted diagonals.

---

## Pseudocode

```plaintext
Function diagonalSort(grid):
    Create a dictionary diagonals to store list of diagonal elements
    
    # Step 1: Extract diagonals
    For each cell (i, j) in grid:
        Append grid[i][j] to diagonals[i - j]
    
    # Step 2: Sort diagonals
    For each key in diagonals:
        If key >= 0:
            Sort diagonals[key] in descending order
        Else:
            Sort diagonals[key] in ascending order
    
    # Step 3: Place sorted values back into grid
    For each cell (i, j) in grid:
        grid[i][j] = diagonals[i - j].pop(0)
    
    Return grid
```

---

## Code Implementation

```python
from collections import defaultdict

def diagonalSort(grid):
    n = len(grid)
    diagonals = defaultdict(list)
    
    # Step 1: Extract diagonals
    for i in range(n):
        for j in range(n):
            diagonals[i - j].append(grid[i][j])
    
    # Step 2: Sort diagonals
    for key in diagonals:
        if key >= 0:
            diagonals[key].sort(reverse=True)  # Non-increasing order
        else:
            diagonals[key].sort()  # Non-decreasing order
    
    # Step 3: Replace sorted values in grid
    for i in range(n):
        for j in range(n):
            grid[i][j] = diagonals[i - j].pop(0)
    
    return grid
```

---

## Code Explanation

1. **Extract Diagonals:**

   - Iterate through the matrix and collect all elements belonging to the same diagonal (based on `i - j`).
   - Store them in a dictionary `diagonals`.

2. **Sort Diagonals:**

   - If `i - j >= 0`, sort in **non-increasing** order.
   - If `i - j < 0`, sort in **non-decreasing** order.

3. **Reconstruct the Matrix:**

   - Iterate through the matrix again, replacing elements with values popped from the sorted diagonals.

---

## Code Complexity

- **Extracting diagonals:** `O(n^2)` (Each element is inserted once).
- **Sorting diagonals:** Each diagonal can have at most `n` elements, so sorting takes `O(n log n)`. Since there are `2n-1` diagonals, the total complexity is `O(n^2 log n)`.
- **Reconstructing matrix:** `O(n^2)` (Each element is placed once).

### **Final Complexity:**

`` (dominated by the sorting step).

---

This solution efficiently sorts the matrix diagonals while maintaining readability and clarity. 🚀


