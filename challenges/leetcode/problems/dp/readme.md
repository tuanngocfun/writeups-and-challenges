# Max Height of Stacked Cuboids

This repository implements an algorithm to solve the **maximum height of stacked cuboids problem**, often referred to as the **box stacking problem** in 3D. It uses **dynamic programming (DP)** and sorting to efficiently compute the solution.

## Problem Statement

You are given a list of cuboids. Each cuboid has three dimensions: width, length, and height. You can rearrange the dimensions of each cuboid as needed. A cuboid `A` can be placed on top of another cuboid `B` if and only if:
- The width of `A` is less than or equal to the width of `B`.
- The length of `A` is less than or equal to the length of `B`.
- The height of `A` is less than or equal to the height of `B`.

Find the **maximum height** of a stack you can create.

---

## Algorithm Explanation

### Core Idea

1. **Sorting Dimensions**:  
   Each cuboid’s dimensions can be rearranged (rotated). By sorting the dimensions of each cuboid in ascending order, we ensure a consistent comparison between cuboids.
   
2. **Sorting Cuboids**:  
   The list of cuboids is sorted by their dimensions in descending order, prioritizing larger base cuboids.

3. **Dynamic Programming (DP)**:  
   Define `dp[i]` as the **maximum height of a stack ending with the `i`-th cuboid**.  
   To calculate `dp[i]`, we iterate through all previous cuboids `j` where `j < i` and check if cuboid `i` can be placed on top of cuboid `j`. If it can, we update:
   ```
   dp[i] = max(dp[i], dp[j] + heightOf(i))
   ```

4. **Result**:  
   The result is the maximum value in the `dp` array.

---

## Mathematical Concepts

### Sorting for Dimensional Consistency
Sorting each cuboid’s dimensions ensures:
```
width <= length <= height
```
This simplifies comparisons and guarantees that any cuboid fits within another cuboid only if its three dimensions are all less than or equal to the respective dimensions of the larger cuboid.

### DP Formula
For a sorted array of cuboids, if cuboid \(i\) can sit on top of cuboid \(j\), the DP formula is:
```
dp[i] = max(dp[i], dp[j] + heightOf(i))
```
where:
- \(dp[j]\) is the maximum height of the stack ending at cuboid \(j\),
- \(heightOf(i)\) is the height of the cuboid \(i\) after sorting.

### Time Complexity
1. Sorting dimensions and cuboids: \(O(n \log n)\),
2. Comparing each cuboid pair in the DP step: \(O(n^2)\).

Total complexity: \(O(n^2)\).

---

## Steps for Implementation

### 1. Input
- A list of cuboids, each with 3 dimensions: `[[width1, length1, height1], ...]`.

### 2. Preprocessing
- **Sort dimensions** of each cuboid in ascending order:  
  e.g., `[width, length, height] = [min, mid, max]`.
- **Sort cuboids** in descending order based on their sorted dimensions.

### 3. Dynamic Programming
- Initialize a DP array of size `n` where `dp[i]` represents the maximum stack height ending with cuboid `i`.
- Iterate through all pairs of cuboids `(j, i)` where `j < i`:
  - If cuboid `i` can sit on cuboid `j`, update:
    ```
    dp[i] = max(dp[i], dp[j] + heightOf(i))
    ```

### 4. Result
- Return the maximum value in the `dp` array.

---

## Pseudocode

```plaintext
function maxHeight(cuboids):
    # Step 1: Sort dimensions of each cuboid
    for each cuboid in cuboids:
        sort(cuboid)

    # Step 2: Sort cuboids by their dimensions (descending order)
    sort(cuboids by [width, length, height] descending)

    # Step 3: Initialize DP array
    n = length(cuboids)
    dp = array of size n, initialized to 0
    result = 0

    # Step 4: Dynamic Programming
    for i = 0 to n-1:
        dp[i] = height(cuboids[i])  # Base case: single cuboid height
        for j = 0 to i-1:
            if canStack(cuboids[j], cuboids[i]):  # Check if i can stack on j
                dp[i] = max(dp[i], dp[j] + height(cuboids[i]))
        result = max(result, dp[i])

    # Step 5: Return the result
    return result

function canStack(cuboid1, cuboid2):
    return width1 <= width2 and length1 <= length2 and height1 <= height2
```

---

## Example Walkthrough

### Input:
```
cuboids = [[50, 45, 20], [95, 37, 53], [45, 23, 12]]
```

### Step 1: Sort Dimensions
Each cuboid is sorted:
```
[[20, 45, 50], [37, 53, 95], [12, 23, 45]]
```

### Step 2: Sort Cuboids
Sort by dimensions in descending order:
```
[[37, 53, 95], [20, 45, 50], [12, 23, 45]]
```

### Step 3: Initialize DP
`dp = [0, 0, 0]`

### Step 4: Dynamic Programming
1. Start with cuboid `[37, 53, 95]`:  
   `dp[0] = 95`
2. For cuboid `[20, 45, 50]`:
   - Can stack on `[37, 53, 95]`:  
     `dp[1] = max(50, 95 + 50) = 145`
3. For cuboid `[12, 23, 45]`:
   - Can stack on `[20, 45, 50]`:  
     `dp[2] = max(45, 145 + 45) = 190`

### Final DP Array:
```
dp = [95, 145, 190]
```

### Result:
```
max(dp) = 190
```

---

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/tuanngocfun/writeups-and-challenges
   cd challenges/leetcode/problems/dp
   ```

2. Run the tests:
   ```bash
   go test ./...
   ```

3. Run benchmarks:
   ```bash
   go test -bench=.
   ```

---

## References

- [Dynamic Programming](https://en.wikipedia.org/wiki/Dynamic_programming)
- [Box Stacking Problem](https://www.geeksforgeeks.org/box-stacking-problem-dp-22/)
- [LeetCode Problem #1691](https://leetcode.com/problems/maximum-height-by-stacking-cuboids/)

---

This implementation ensures correctness and efficiency, making it suitable for competitive programming and real-world applications alike.

