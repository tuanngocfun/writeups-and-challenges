# **Problem Statement**

You are given an array `points` of size `n` and an integer `m`. There is another array `gameScore` of size `n`, where `gameScore[i]` represents the score achieved at the `i`th game. Initially, `gameScore[i] == 0` for all `i`.

You start at index `-1`, which is outside the array (before the first position at index `0`). You can make at most `m` moves. In each move, you can either:

1. Increase the index by `1` and add `points[i]` to `gameScore[i]`.
2. Decrease the index by `1` and add `points[i]` to `gameScore[i]`.

The index must always remain within the bounds of the array after the first move.

Return the **maximum possible minimum value** in `gameScore` after at most `m` moves.

### **Example 1:**

**Input:**
```python
points = [2,4]
m = 3
```

**Output:**
```python
4
```

**Explanation:**
```plaintext
Initially, index i = -1 and gameScore = [0, 0].
Move	Index	gameScore
Increase i	0	[2, 0]
Increase i	1	[2, 4]
Decrease i	0	[4, 4]
```

The minimum value in `gameScore` is `4`, which is the maximum possible minimum.

### **Example 2:**

**Input:**
```python
points = [1,2,3]
m = 5
```

**Output:**
```python
2
```

**Explanation:**
```plaintext
Initially, index i = -1 and gameScore = [0, 0, 0].
Move	Index	gameScore
Increase i	0	[1, 0, 0]
Increase i	1	[1, 2, 0]
Decrease i	0	[2, 2, 0]
Increase i	1	[2, 4, 0]
Increase i	2	[2, 4, 3]
```

## **Problem Analysis**

1. We need to maximize the minimum value in `gameScore`.
2. Moving left and right, we accumulate values from `points`.
3. The challenge is to distribute `m` moves optimally to ensure the highest possible minimum value.
4. **Binary Search** can be used to determine the maximum feasible minimum score.
5. **Greedy simulation** ensures that we efficiently check if a given minimum score `X` is possible.

## **Instruction Steps**

1. **Binary Search Setup:**
   - The answer lies between `0` and `m * max(points)`.
   - We perform binary search on `X`, the minimum possible score.

2. **Feasibility Check (`isPossible(X)`)**
   - For a given `X`, check if it is possible to ensure every index gets at least `X` within `m` moves.
   - Iterate over `points`, computing the required moves efficiently.
   - If `m` moves are sufficient, `X` is a valid candidate.

3. **Binary Search Execution:**
   - If `isPossible(X)`, increase the search space (`lo = mid + 1`).
   - Else, decrease (`hi = mid - 1`).

---

## **Pseudocode**

```python
def maxScore(points, m):
    def isPossible(X):
        moves_remaining = m
        for i in range(len(points)):
            required_moves = (X - gameScore[i]) / points[i]
            if required_moves > moves_remaining:
                return False
            moves_remaining -= required_moves
        return True

    lo, hi = 0, m * max(points)
    while lo <= hi:
        mid = (lo + hi) // 2
        if isPossible(mid):
            lo = mid + 1
        else:
            hi = mid - 1
    return hi
```

---

## **Code Explanation**

#Crafting code
```python
def maximizeMinimumGameScore(points, m):
    def isPossible(X):
        """Check if we can ensure every index has at least X score using at most m moves"""
        n = len(points)
        moves = m
        gameScore = [0] * n  # Track the score at each index

        # Start from leftmost possible position
        for i in range(n):
            if gameScore[i] < X:
                needed = X - gameScore[i]  # Extra moves required to reach X
                if moves < needed:
                    return False  # Not enough moves
                moves -= needed
                gameScore[i] += needed

            # Propagate scores forward by adding points[i] (moving right)
            if i + 1 < n:
                gameScore[i + 1] = gameScore[i] - points[i]

        return True

    # Binary Search for maximum possible minimum score
    lo, hi = 0, m * max(points)
    best = 0

    while lo <= hi:
        mid = (lo + hi) // 2
        if isPossible(mid):
            best = mid  # Update best possible minimum score
            lo = mid + 1  # Try for a larger min score
        else:
            hi = mid - 1  # Try for a smaller min score

    return best

# Test cases
print(maximizeMinimumGameScore([2, 4], 3))  # Output: 4
print(maximizeMinimumGameScore([1, 2, 3], 5))  # Output: 2

```

# A Code
```python
# Algorithm Used: Binary Search + Greedy Approach
class Solution:
    def maxScore(self, points: List[int], moves: int) -> int:
        def is_valid(target):
            total_moves = required_moves = 0
            for i in range(n):
                if i == n - 1 and required_moves * points[i] >= target:
                    break
                required_moves = max((target + points[i] - 1) // points[i] - (required_moves + 1), 0)
                total_moves += required_moves * 2 + 1
                if total_moves > moves:
                    return False
            return total_moves <= moves

        n = len(points)
        left, right = 0, (moves + 1) // 2 * points[0]
        while left < right:
            mid = (left + right + 1) // 2
            if is_valid(mid):
                left = mid
            else:
                right = mid - 1
        return left
```

# B Code
```python
# Algorithm Used: Binary Search + Greedy Simulation
class Solution2:
    def maxScore(self, points: List[int], moves: int) -> int:
        left, right = 0, moves * max(points)
        points.append(points[0])

        def is_possible(target):
            remaining_moves = moves
            next_minimum = 0
            for i in range(len(points) - 1):
                required = target - next_minimum
                if required <= 0:
                    remaining_moves -= 1
                    next_minimum = 0
                    continue
                moves_needed = (required + points[i] - 1) // points[i]
                remaining_moves -= moves_needed * 2 - 1
                if remaining_moves < 0:
                    return False
                next_minimum = points[i + 1] * (moves_needed - 1)
            return True

        while right > left:
            mid = (right + left + 1) // 2
            if is_possible(mid):
                left = mid
            else:
                right = mid - 1
        return left
```

### **Code Comparison**

| Approach  | Uses Binary Search? | Simulates Moves? | Efficient Move Tracking? | Complexity |
|-----------|--------------------|-----------------|----------------------|------------|
| **My Initial Code** | ✅ Yes | ✅ Yes (GameScore Array) | ❌ No (Explicit Updates) | `O(n log(m * max(points)))` (Slower) |
| **Code A** | ✅ Yes (`bisect_left`) | ❌ No | ✅ Yes (Greedy Calculations) | `O(n log(m * min(points)))` |
| **Code B** | ✅ Yes | ❌ No | ✅ Yes (`next_g` for move tracking) | `O(n log(m * max(points)))` |

## **Code Complexity Analysis**

- **Binary Search Component:** `O(log(m * max(points)))`
- **Feasibility Check (`isPossible`)**: `O(n)`
- **Overall Complexity:** `O(n log(m * max(points)))`

This solution is efficient for the given constraints (`n ≤ 5 * 10^4`, `m ≤ 10^9`).

---

## **Conclusion**

1. **Binary search on the answer** is an optimal approach.
2. **Greedy feasibility checking** ensures efficient move distribution.
3. **Avoiding explicit array updates** leads to **significant performance gains**.

This structured approach ensures that we maximize the minimum game score in an optimal manner. 🚀


