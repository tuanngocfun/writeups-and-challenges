# Problem Statement

You are given an integer array `groups`, where `groups[i]` represents the size of the ith group. You are also given an integer array `elements`.

Your task is to assign one element to each group based on the following rules:
- An element `elements[j]` can be assigned to a group `groups[i]` if `groups[i]` is divisible by `elements[j]`.
- If there are multiple elements that can be assigned, assign the element with the smallest index `j`.
- If no element satisfies the condition for a group, assign `-1` to that group.

Return an integer array `assigned`, where `assigned[i]` is the index of the element chosen for group `i`, or `-1` if no suitable element exists.

**Example 1:**

```
Input: groups = [8,4,3,2,4], elements = [4,2]
Output: [0,0,-1,1,0]
```

**Example 2:**

```
Input: groups = [2,3,5,7], elements = [5,3,3]
Output: [-1,1,0,-1]
```

**Example 3:**

```
Input: groups = [10,21,30,41], elements = [2,1]
Output: [0,1,0,1]
```

---

# Problem Analysis

- The constraints indicate that `groups[i]` and `elements[i]` can be large (up to `10^5`), so we need an efficient solution.
- A brute force approach iterating over all elements for each group would be too slow (`O(N*M)`).
- Instead, we can use a hash map (`divisor_map`) to store the smallest index of each `elements[j]`, then iterate over divisors of each `groups[i]` efficiently (`O(sqrt(N))`).

---

# Instruction Steps

1. **Build a Hash Map:** Store the smallest index for each unique element in `elements`.
2. **Iterate Over Groups:** For each `groups[i]`, find its divisors up to `sqrt(groups[i])`.
3. **Find the Smallest Indexed Element:** Use the precomputed hash map to find the valid element with the lowest index.
4. **Construct the Result:** Store the assigned index in the result array or `-1` if no element matches.

---

# Pseudocode

```
function assign_elements(groups, elements):
    divisor_map = {} // Stores the smallest index for each element
    for index, num in elements:
        if num not in divisor_map:
            divisor_map[num] = index
    
    result = []
    for g in groups:
        assigned_index = -1
        for d in range(1, sqrt(g) + 1):
            if g % d == 0:
                if d in divisor_map:
                    assigned_index = min(assigned_index, divisor_map[d])
                if g/d in divisor_map:
                    assigned_index = min(assigned_index, divisor_map[g/d])
        result.append(assigned_index)
    return result
```

---

# Python Code Implementation

```python
from math import isqrt

def assign_elements(groups, elements):
    # Step 1: Build a dictionary mapping element value to smallest index
    divisor_map = {}
    for idx, num in enumerate(elements):
        if num not in divisor_map:
            divisor_map[num] = idx
    
    # Step 2: Assign elements to groups based on divisibility constraints
    result = []
    for g in groups:
        assigned_idx = -1
        
        # Step 3: Find the smallest indexed divisor
        for d in range(1, isqrt(g) + 1):
            if g % d == 0:
                if d in divisor_map:
                    assigned_idx = min(assigned_idx, divisor_map[d]) if assigned_idx != -1 else divisor_map[d]
                if (g // d) in divisor_map:
                    assigned_idx = min(assigned_idx, divisor_map[g // d]) if assigned_idx != -1 else divisor_map[g // d]
        
        result.append(assigned_idx)
    
    return result

# Example Test Case
groups = [8, 4, 3, 2, 4]
elements = [4, 2]
print(assign_elements(groups, elements)) # Output: [0, 0, -1, 1, 0]
```

---

# Full Code Explanation

1. **Preprocessing Elements:**
   - We store each `element[j]` in a dictionary `divisor_map` with its **smallest index**.
   - This ensures **O(1) lookup time** when searching for valid divisors.

2. **Iterating Through Groups:**
   - For each group `groups[i]`, we iterate through **its divisors** up to `sqrt(groups[i])`.
   - We check both divisors (`d` and `g/d`) to see if they exist in `divisor_map`.

3. **Finding the Smallest Indexed Element:**
   - If multiple elements can be assigned, we select the **one with the lowest index**.

4. **Final Result:**
   - If no element is valid for a group, we store `-1`.

---

# Code Complexity Analysis

- **Building `divisor_map`** → `O(N)` (iterating over elements list once)
- **Processing Groups:**
  - Each group iterates over **O(sqrt(groups[i]))** divisors.
  - In the worst case, we have **O(M sqrt(M))** operations.
- **Overall Complexity:** `O(N + M sqrt(M))`, which is **efficient for large inputs**.

---

# Summary
- **Used a hashmap** to efficiently look up element indices.
- **Iterated over divisors** of each group to find the best match.
- **Optimized with `sqrt(N)` iteration** instead of brute force.
- **Achieved an optimal time complexity of `O(N + M sqrt(M))`**.

This approach ensures that the solution is **scalable and performant** even for large constraints. 🚀


