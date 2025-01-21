# Double Slice Maximum Sum Problem

## Problem Statement
Given an array `A` of integers, a **double slice** is defined as a subsequence of three indices `(X, Y, Z)` where:
- \(0 \leq X < Y < Z < N\)
- The sum of the double slice is the sum of the elements in the array excluding `A[X]`, `A[Y]`, and `A[Z]`. 

Formally, the double slice sum is:
\[
\text{sum}(A[X+1:Y]) + \text{sum}(A[Y+1:Z])
\]

Write a function `solution(A)` that returns the maximum possible sum of a double slice for a given array `A`.

---

## Instructions
1. Read the input array `A`.
2. Compute the maximum subarray sums ending at each position (`max_ending_here`) and starting at each position (`max_starting_here`).
3. Use these values to calculate the maximum possible double slice sum by iterating through the array.
4. Return the result.

---

## Pseudocode

### Step 1: Input Validation
- If the array length is less than 4, return 0 (not enough elements for a double slice).

### Step 2: Compute Auxiliary Arrays
1. Create `max_ending_here` to store the maximum sum of subarrays ending at each position.
   - Initialize all elements to 0.
   - Iterate from left to right starting at index 1.
   - For each index `i`, compute:
     \[
     \text{max\_ending\_here}[i] = \max(0, \text{max\_ending\_here}[i-1] + A[i])
     \]
2. Create `max_starting_here` to store the maximum sum of subarrays starting at each position.
   - Initialize all elements to 0.
   - Iterate from right to left starting at index `N-2`.
   - For each index `i`, compute:
     \[
     \text{max\_starting\_here}[i] = \max(0, \text{max\_starting\_here}[i+1] + A[i])
     \]

### Step 3: Calculate Maximum Double Slice Sum
1. Initialize `max_sum` to 0.
2. Iterate through indices `1` to `N-2` (valid middle slice positions).
3. For each `i`, calculate:
   \[
   \text{current\_sum} = \text{max\_ending\_here}[i-1] + \text{max\_starting\_here}[i+1]
   \]
4. Update `max_sum` with the maximum of its current value and `current_sum`.

### Step 4: Return the Result
Return `max_sum` as the result.

---

## Code Implementation

```python
def solution(A):
    """
    Calculate the maximal sum of any double slice.

    :param A: List of integers
    :return: Maximal sum of any double slice
    """
    N = len(A)
    if N < 4:
        return 0

    max_ending_here = [0] * N
    max_starting_here = [0] * N

    # Compute max sum of subarray ending at each position (excluding the position)
    for i in range(1, N - 1):
        max_ending_here[i] = max(0, max_ending_here[i - 1] + A[i])

    # Compute max sum of subarray starting at each position (excluding the position)
    for i in range(N - 2, 0, -1):
        max_starting_here[i] = max(0, max_starting_here[i + 1] + A[i])

    # Calculate the maximum double slice sum
    max_sum = 0
    for i in range(1, N - 1):
        max_sum = max(max_sum, max_ending_here[i - 1] + max_starting_here[i + 1])

    return max_sum
```

---

## Explanation of Each Part

### 1. **Auxiliary Arrays (`max_ending_here` and `max_starting_here`):**
- `max_ending_here[i]`: Stores the maximum sum of a subarray ending at index `i` (excluding `A[i]`).
- `max_starting_here[i]`: Stores the maximum sum of a subarray starting at index `i` (excluding `A[i]`).

### 2. **Main Loop to Compute `max_sum`:**
- For each valid middle slice index `i`, the maximum double slice sum is:
  - Sum of the maximum subarray ending before `i`, and
  - Sum of the maximum subarray starting after `i`.

### 3. **Final Calculation:**
- Iterates through the array once to find the maximum value of `max_ending_here[i - 1] + max_starting_here[i + 1]` for each valid `i`.

---

## Complexity Analysis

### Time Complexity
1. Computing `max_ending_here`: \(O(N)\)
2. Computing `max_starting_here`: \(O(N)\)
3. Iterating through the array to compute `max_sum`: \(O(N)\)

**Total Time Complexity:** \(O(N)\)

### Space Complexity
1. `max_ending_here` and `max_starting_here` arrays: \(O(N)\)

**Total Space Complexity:** \(O(N)\)

---

## Example Execution
### Input:
```python
A = [3, 2, 6, -1, 4, 5, -1, 2]
```
### Execution:
1. Compute `max_ending_here`:
   ```python
   [0, 2, 8, 7, 11, 16, 15, 0]
   ```
2. Compute `max_starting_here`:
   ```python
   [0, 16, 14, 11, 7, 2, 0, 0]
   ```
3. Calculate `max_sum`:
   - For `i = 1`: `max_ending_here[0] + max_starting_here[2] = 0 + 14 = 14`
   - For `i = 2`: `max_ending_here[1] + max_starting_here[3] = 2 + 11 = 13`
   - For `i = 3`: `max_ending_here[2] + max_starting_here[4] = 8 + 7 = 15`
   - For `i = 4`: `max_ending_here[3] + max_starting_here[5] = 7 + 2 = 14`
   - For `i = 5`: `max_ending_here[4] + max_starting_here[6] = 11 + 0 = 11`

   **Max Sum:** `17`

### Output:
```python
17

