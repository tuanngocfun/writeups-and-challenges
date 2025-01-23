# Nailing Planks Problem: Detailed Solution

## Problem Statement

You are given two non-empty arrays `A` and `B` consisting of `N` integers. These arrays represent `N` planks. More precisely:
- `A[K]` is the start position of the K-th plank.
- `B[K]` is the end position of the K-th plank.

Next, you are given a non-empty array `C` consisting of `M` integers. This array represents `M` nails. More precisely:
- `C[I]` is the position where you can hammer in the I-th nail.

We say that a plank `(A[K], B[K])` is nailed if there exists a nail `C[I]` such that `A[K] ≤ C[I] ≤ B[K]`.

The goal is to find the minimum number of nails that must be used until all the planks are nailed. In other words, you should find a value `J` such that all planks will be nailed after using only the first `J` nails. More precisely, for every plank `(A[K], B[K])` such that `0 ≤ K < N`, there should exist a nail `C[I]` such that `I < J` and `A[K] ≤ C[I] ≤ B[K]`.

For example, given arrays `A`, `B` such that:

```plaintext
A[0] = 1    B[0] = 4
A[1] = 4    B[1] = 5
A[2] = 5    B[2] = 9
A[3] = 8    B[3] = 10
```

Four planks are represented: `[1, 4]`, `[4, 5]`, `[5, 9]`, and `[8, 10]`.

Given array `C` such that:

```plaintext
C[0] = 4
C[1] = 6
C[2] = 7
C[3] = 10
C[4] = 2
```

If we use the following nails:

- **0**: Planks `[1, 4]` and `[4, 5]` will both be nailed.
- **0, 1**: Planks `[1, 4]`, `[4, 5]`, and `[5, 9]` will be nailed.
- **0, 1, 2**: Planks `[1, 4]`, `[4, 5]`, and `[5, 9]` will still be nailed.
- **0, 1, 2, 3**: All the planks will be nailed.

Thus, **four** is the minimum number of nails that, used sequentially, allow all the planks to be nailed.

Write a function:

```java
class Solution { public int solution(int[] A, int[] B, int[] C); }
```

that, given two non-empty arrays `A` and `B` consisting of `N` integers and a non-empty array `C` consisting of `M` integers, returns the minimum number of nails that, used sequentially, allow all the planks to be nailed.

If it is not possible to nail all the planks, the function should return `−1`.

For example, given arrays `A`, `B`, `C` such that:

```plaintext
A[0] = 1    B[0] = 4
A[1] = 4    B[1] = 5
A[2] = 5    B[2] = 9
A[3] = 8    B[3] = 10

C[0] = 4
C[1] = 6
C[2] = 7
C[3] = 10
C[4] = 2
```

The function should return `4`, as explained above.

### Assumptions

- `N` and `M` are integers within the range `[1..30,000]`.
- Each element of arrays `A`, `B`, and `C` is an integer within the range `[1..2*M]`.
- `A[K] ≤ B[K]` for all `0 ≤ K < N`.

---

## Explanation of the Problem

### What Does the Problem Mean?

The task is to determine the **minimum number of nails required** to ensure that all the planks are securely nailed. A plank is nailed if any nail falls within its range `[A[K], B[K]]`.

The solution must:
1. Minimize the number of nails used.
2. Guarantee that all planks are nailed using only the first `J` nails.

This is a classic problem of optimizing resource usage while satisfying constraints.

### How to Understand the Problem Properly

1. **Input Representation**:
   - `A` and `B` define ranges for each plank.
   - `C` provides possible nail positions.

2. **Key Question**:
   - "What is the smallest `J` such that all planks are nailed using the first `J` nails?"

3. **Requirements**:
   - Every plank `[A[K], B[K]]` must have at least one nail `C[I]` such that `A[K] ≤ C[I] ≤ B[K]`.
   - The solution must minimize `J` (the number of nails).

### Problem Requirements in Detail

- **Planks**:
  - Each plank is a range `[A[K], B[K]]` where `1 ≤ A[K] ≤ B[K]`.
- **Nails**:
  - Each nail is positioned at `C[I]`.
- **Output**:
  - Minimum number of nails `J` needed to nail all planks.
  - If not all planks can be nailed, return `-1`.

For instance:
- A plank `[5, 9]` is nailed if any `C[I]` exists such that `5 ≤ C[I] ≤ 9`.
- If no such `C[I]` exists for any plank, the task is impossible, and the result is `-1`.

---

## Solution Steps

1. **Preprocessing**:
   - Calculate the maximum position (`maxPos`) by finding the maximum value in `B` and `C`. This determines the size of the prefix sum array used for efficient range queries.

2. **Binary Search**:
   - Use binary search to find the minimum number of nails (`mid`) needed to nail all planks.

3. **Prefix Sum for Nail Positions**:
   - Build a prefix sum array to mark where nails are placed. The prefix sum helps efficiently check if any nail exists within a given range `[A[K], B[K]]`.

4. **Validation of Planks**:
   - For each plank `(A[K], B[K])`, check if there is at least one nail in its range using the prefix sum array.

5. **Edge Case Handling**:
   - Handle cases where the start of the plank is at position `1` to avoid array index errors.

---

## Introduction to Binary Search Algorithm

### 14.1 Intuition

Binary search is a powerful algorithm for solving problems that involve sorted data. Its core idea is to repeatedly halve the search space until the desired result is found. 

Imagine a game where you guess a number between 1 and 16, and the computer tells you whether the guess is correct, too high, or too low. Instead of guessing sequentially, you can guess the middle number each time, reducing the candidate numbers by half. This strategy minimizes the number of guesses, achieving logarithmic efficiency.

### 14.2 Implementation

A binary search operates on sorted data. For example, to find a target value `x` in a sorted array `A`:

```python
def binarySearch(A, x):
    n = len(A)
    beg = 0
    end = n - 1
    result = -1
    while beg <= end:
        mid = (beg + end) // 2
        if A[mid] <= x:
            beg = mid + 1
            result = mid
        else:
            end = mid - 1
    return result
```

### 14.3 Binary Search on the Result

Binary search is particularly useful for optimization problems, where we aim to find the smallest or largest value that satisfies a condition. In such cases, the solution space is a range of integers, and binary search is used to identify the optimal value.

### 14.4 Exercise: Roof Holes Problem

#### Problem:
You have an array of binary values `A` representing a roof with holes (`1` indicates a hole). You are given `k` boards of the same size. The task is to find the minimum board size required to cover all holes.

#### Solution:
Binary search is used to determine the minimum size of the boards. A helper function checks if a given size is sufficient by greedily covering the holes from left to right.

---

## Pseudocode

```plaintext
function solution(A, B, C):
    maxPos = max(max(B), max(C))
    left = 1
    right = length(C)
    result = -1

    while left <= right:
        mid = (left + right) // 2
        if canNailAllPlanks(A, B, C, mid, maxPos):
            result = mid
            right = mid - 1
        else:
            left = mid + 1

    return result

function canNailAllPlanks(A, B, C, nailCount, maxPos):
    prefix = array of size (maxPos + 1) initialized to 0

    # Mark nail positions in the prefix array
    for i from 0 to nailCount - 1:
        prefix[C[i]] += 1

    # Compute prefix sum
    for i from 1 to maxPos:
        prefix[i] += prefix[i - 1]

    # Check if all planks are nailed
    for i from 0 to length(A) - 1:
        start = A[i]
        end = B[i]
        if prefix[end] - (prefix[start - 1] if start > 1 else 0) == 0:
            return false

    return true
```


---

## Code Implementation

```java
import java.util.*;

class Solution {
    public int solution(int[] A, int[] B, int[] C) {
        int N = A.length;
        int M = C.length;

        // Find the maximum position
        int maxPos = Math.max(Arrays.stream(B).max().orElse(0), Arrays.stream(C).max().orElse(0));

        int left = 1;
        int right = M;
        int result = -1;

        while (left <= right) {
            int mid = (left + right) / 2;
            if (canNailAllPlanks(A, B, C, mid, maxPos)) {
                result = mid;
                right = mid - 1; // Try fewer nails
            } else {
                left = mid + 1; // Increase nails
            }
        }

        return result;
    }

    private boolean canNailAllPlanks(int[] A, int[] B, int[] C, int nailCount, int maxPos) {
        // Create prefix sum array to mark nail positions
        int[] prefix = new int[maxPos + 1];
        for (int i = 0; i < nailCount; i++) {
            prefix[C[i]]++;
        }

        // Compute prefix sum
        for (int i = 1; i <= maxPos; i++) {
            prefix[i] += prefix[i - 1];
        }

        // Check if all planks are nailed
        for (int i = 0; i < A.length; i++) {
            int start = A[i];
            int end = B[i];
            if (prefix[end] - (start > 1 ? prefix[start - 1] : 0) == 0) {
                return false;
            }
        }

        return true;
    }
}
```

---

## Detailed Explanation of the Code

### Function `solution`
1. **Input**:
   - `A`, `B`: Arrays defining the start and end positions of planks.
   - `C`: Array defining the positions of nails.
2. **Output**:
   - Minimum number of nails required to nail all planks, or `-1` if not possible.
3. **Steps**:
   - Calculate the maximum possible position (`maxPos`) for the prefix sum array.
   - Use binary search to determine the minimum number of nails required.
   - Call `canNailAllPlanks` to verify if all planks can be nailed with the current number of nails.

### Function `canNailAllPlanks`
1. **Input**:
   - `A`, `B`: Planks.
   - `C`: Nails.
   - `nailCount`: Number of nails to use.
   - `maxPos`: Maximum position for prefix array.
2. **Output**:
   - `true` if all planks can be nailed, otherwise `false`.
3. **Steps**:
   - Build a prefix sum array to mark nail positions.
   - Compute prefix sums to enable efficient range queries.
   - For each plank, check if a nail exists in its range using the prefix sum array.

### Edge Case Handling
```java
if (prefix[end] - (start > 1 ? prefix[start - 1] : 0) == 0) {
    return false;
}
```
- If the plank starts at position `1`, ensure no out-of-bounds error by checking the prefix array carefully.

---

## Complexity Analysis

1. **Time Complexity**:
   - Binary Search: \(O(\log(M))\)
   - For each binary search step:
     - Prefix array construction: \(O(M)\)
     - Plank validation: \(O(N)\)
   - Total: \(O((N + M) \cdot \log(M))\)

2. **Space Complexity**:
   - Prefix array: \(O(\text{maxPos})\)

---

## Key Observations

1. The prefix sum array significantly reduces the complexity of range queries, which would otherwise require \(O(N \cdot M)\) operations.
2. Binary search efficiently minimizes the number of nails by narrowing the search space.
3. The solution handles edge cases (e.g., single plank/nail, overlapping ranges) robustly.

