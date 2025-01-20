# **LeetCode Problem: First Completely Painted Row or Column**

## **Problem Statement**
You are given:
- An integer array `arr` of size \( m \times n \) (all integers are unique and range from 1 to \( m \times n \)).
- An \( m \times n \) matrix `mat`, which contains all the integers in the same range.

Starting from the first index in `arr`, you paint the corresponding cell in `mat`. A row or column in the matrix is considered completely painted if all its cells are painted. 

**Return** the smallest index \( i \) in `arr` such that either a row or column in the matrix becomes completely painted.

### **Constraints**
1. \( 1 \leq m, n \leq 10^5 \)
2. \( 1 \leq arr.length = m \times n \)
3. \( 1 \leq arr[i], mat[r][c] \leq m \times n \)

---

## **Examples**

### **Example 1**
**Input**:
```plaintext
arr = [1, 3, 4, 2]
mat = [[1, 4], [2, 3]]
```

**Output**:
```plaintext
2
```

**Explanation**:
- After processing `arr[0] = 1`:  
  ```
  X  4
  2  3
  ```
- After processing `arr[1] = 3`:  
  ```
  X  4
  2  X
  ```
- After processing `arr[2] = 4`:  
  ```
  X  X
  2  X
  ```
  The first row is completely painted at index 2.

---

### **Example 2**
**Input**:
```plaintext
arr = [2, 8, 7, 4, 1, 3, 5, 6, 9]
mat = [[3, 2, 5], [1, 4, 6], [8, 7, 9]]
```

**Output**:
```plaintext
3
```

**Explanation**:
- After processing `arr[3] = 4`, column 2 is completely painted.

---

### **Example 3**
**Input**:
```plaintext
arr = [1, 4, 5, 2, 6, 3]
mat = [[4, 3, 5], [1, 2, 6]]
```

**Output**:
```plaintext
1
```

**Explanation**:
- After processing `arr[1] = 4`, row 2 is completely painted.

---

## **Instructions**

1. Build a lookup table to map every value in the matrix to its `(row, col)` position for efficient lookup.
2. Track how many cells in each row and column have been painted using counters.
3. Simulate painting the cells as per the `arr` values.
4. Stop when any row or column is completely painted.

---

## **Pseudocode**
```plaintext
1. Parse the dimensions of the matrix `m` and `n`.
2. Create a lookup table:
    - Iterate over the matrix and map each value to its `(row, col)` position.
3. Initialize counters for rows and columns:
    - `rowCounts` of size `m` initialized to 0.
    - `colCounts` of size `n` initialized to 0.
4. Iterate through `arr`:
    - For each value, find its position `(x, y)` using the lookup table.
    - Increment the corresponding row and column counters.
    - If a row counter equals `n` (number of columns) or a column counter equals `m` (number of rows), return the current index.
5. Return `-1` if no row or column is fully painted (edge case).
```

---

## **Code Implementation**

```python
from typing import List

class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        # Step 1: Get matrix dimensions
        m, n = len(mat), len(mat[0])

        # Step 2: Create a lookup table for matrix values -> (row, col)
        lookup = {}
        for i in range(m):
            for j in range(n):
                lookup[mat[i][j]] = (i, j)

        # Step 3: Initialize row and column counters
        rowCounts = [0] * m
        colCounts = [0] * n

        # Step 4: Iterate through the array and paint the matrix
        for idx, val in enumerate(arr):
            # Get the (row, col) position of the current number
            x, y = lookup[val]

            # Increment the counters for the respective row and column
            rowCounts[x] += 1
            colCounts[y] += 1

            # Check if row or column is fully painted
            if rowCounts[x] == n or colCounts[y] == m:
                return idx

        # If no row or column is fully painted, return -1
        return -1
```

---

## **Explanation of Each Part**

1. **Matrix Dimensions**:
   - `m` and `n` are the number of rows and columns, respectively, derived using `len()`.

2. **Lookup Table**:
   - A dictionary `lookup` maps each matrix value to its position `(row, col)`.
   - This ensures that we can access a cell's location in \( O(1) \) time.

3. **Counters**:
   - `rowCounts`: Tracks how many cells in each row are painted.
   - `colCounts`: Tracks how many cells in each column are painted.

4. **Painting Simulation**:
   - For each value in `arr`, locate its position using `lookup` and increment the respective row/column counters.
   - Check if any row or column is completely painted.

5. **Return Index**:
   - As soon as a row or column is fully painted, return the current index.
   - If no row/column is fully painted after processing `arr` (edge case), return `-1`.

---

## **Complexity Analysis**

1. **Time Complexity**:
   - **Lookup Table**: \( O(m \times n) \), iterating over the entire matrix once.
   - **Processing `arr`**: \( O(m \times n) \), iterating over all elements in `arr`.
   - Total: \( O(m \times n) \).

2. **Space Complexity**:
   - **Lookup Table**: \( O(m \times n) \), storing each matrix element.
   - **Counters**: \( O(m + n) \), storing row and column counts.
   - Total: \( O(m \times n) \).

---

## **Test Cases**

### Test Case 1
**Input**:
```plaintext
arr = [1, 3, 4, 2]
mat = [[1, 4], [2, 3]]
```
**Output**:
```plaintext
2
```

---

### Test Case 2
**Input**:
```plaintext
arr = [2, 8, 7, 4, 1, 3, 5, 6, 9]
mat = [[3, 2, 5], [1, 4, 6], [8, 7, 9]]
```
**Output**:
```plaintext
3
```

---

### Test Case 3
**Input**:
```plaintext
arr = [1, 4, 5, 2, 6, 3]
mat = [[4, 3, 5], [1, 2, 6]]
```
**Output**:
```plaintext
1

