# **Frequencies of Shortest Supersequences**

## **Problem Statement**
You are given an array of strings `words`, where each string has exactly two lowercase English letters. Your task is to find all shortest common supersequences (SCS) of `words` that are not permutations of each other.

A **shortest common supersequence** is a string of minimum length that contains each string in `words` as a subsequence.

Return a 2D array of integers `freqs` that represent all possible SCSs. Each `freqs[i]` is an array of size 26, representing the frequency of each letter in the lowercase English alphabet for a single SCS. You may return the frequency arrays in any order.

### **Example 1**
#### **Input:**
```python
words = ["ab","ba"]
```
#### **Output:**
```python
[[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 [2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
```
### **Example 2**
#### **Input:**
```python
words = ["aa","ac"]
```
#### **Output:**
```python
[[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
```

### **Constraints**
- `1 <= words.length <= 256`
- `words[i].length == 2`
- All strings in `words` will altogether be composed of no more than 16 unique lowercase letters.
- All strings in `words` are unique.

---

## **Problem Analysis**
1. Each letter in the alphabet can appear at most twice in an SCS.
2. The problem involves finding the minimum supersequence length that covers all pairs in `words`.
3. The adjacency relationships among letters suggest using graph-based algorithms, such as **Strongly Connected Components (SCCs)** and **Topological Sorting**.
4. We need to ensure a valid sequence ordering while satisfying necessary frequency constraints.
5. A valid ordering check using **topological sorting with DFS** is necessary to ensure a proper arrangement.

---

## **Step-by-Step Instructions**
1. **Extract Unique Letters:** Identify and sort unique letters appearing in `words`.
2. **Build Adjacency Graph:** Create an adjacency list representing the directed relationships between letters.
3. **Detect Cycles & SCCs:** Use **Tarjan’s SCC Algorithm** to find strongly connected components (SCCs).
4. **Compute 2-Cycles & 3-Cycles:** Identify bidirectional connections and three-letter cycles to enforce constraints.
5. **Backtrack over Frequency Assignments:**
   - Choose frequency for each letter (`1` or `2`).
   - Validate against SCC, 2-cycle, and 3-cycle constraints.
   - Use **DFS + Memoization** to check for valid topological orderings.
6. **Convert to Alphabet Frequencies:** Map valid solutions to a `26`-length array for output.

---

## **Pseudocode**
```python
function supersequences(words):
    extract unique letters from words, sort them
    build adjacency graph adj and detect self-loops
    compute SCCs using Tarjan’s SCC algorithm
    identify 2-cycles and 3-cycles
    build in_edges list for topological validation
    define a DFS function for ordering validation
    backtrack over frequency assignments:
        apply SCC, 2-cycle, and 3-cycle constraints
        validate ordering using topological DFS
    convert solutions to 26-length frequency vectors
    return valid solutions
```

---

## **Code Implementation**
```python
class Solution(object):
    def supersequences(self, words):
        # Step 1: Extract unique letters
        letters_set = set()
        for w in words:
            letters_set.update(w)
        letters_list = sorted(letters_set)
        letter_to_idx = {c: i for i, c in enumerate(letters_list)}
        k = len(letters_list)

        # Step 2: Build adjacency graph
        adj = [[] for _ in range(k)]
        same = [False] * k
        edge_set = set()
        for w in words:
            x = letter_to_idx[w[0]]
            y = letter_to_idx[w[1]]
            if x == y:
                same[x] = True
            else:
                adj[x].append(y)
                edge_set.add((x, y))

        # Step 3: Compute SCCs using Tarjan’s Algorithm
        sccs = self.tarjan_SCC(adj)

        # Step 4: Compute cycles
        two_cycles = [(x, y) for (x, y) in edge_set if (y, x) in edge_set and x < y]
        three_cycles = set(tuple(sorted([x, y, z])) for x, y in edge_set for z in range(k)
                          if (y, z) in edge_set and (z, x) in edge_set and x != y and y != z and z != x)

        # Step 5: Validate order using DFS & Backtracking
        def valid_order(freq):
            ... # (DFS + memoization for valid topological order)
        
        def backtrack(i, freq, cur_sum):
            ... # (Check SCC, cycle constraints, and valid orderings)
        
        # Step 6: Convert to 26-length array
        ...
        return ans

    def tarjan_SCC(self, adj):
        ... # (Standard Tarjan’s SCC Algorithm Implementation)

    def check_scc_rule(self, freq, same, sccs):
        ... # (Ensure valid SCC constraints are met)
```

---

## **Code Analysis**
### **Algorithm Breakdown**
- **Graph Construction:** \( O(n) \)
- **Tarjan’s SCC Algorithm:** \( O(V + E) \)
- **Cycle Detection:** \( O(k^3) \) (since k ≤ 16, this is feasible)
- **Backtracking:** \( O(2^k) \) in the worst case (exponential growth in k)
- **Valid Ordering Check:** \( O(2^k) \) (DFS + Memoization optimizations)

### **Optimizations Used**
1. **Topological Sorting via DFS:** Efficiently ensures a valid ordering exists.
2. **Memoization in DFS:** Avoids recomputation for repeated states.
3. **Constraint Pruning:** The SCC and cycle checks eliminate invalid candidates early.

---

## **Code Complexity Analysis**
### **Time Complexity**
| Step | Complexity |
|------|------------|
| Graph Construction | \( O(n) \) |
| SCC Computation (Tarjan’s Algorithm) | \( O(V + E) \) |
| Cycle Detection | \( O(k^3) \) |
| Backtracking over Assignments | \( O(2^k) \) |
| Valid Order Check (DFS + Memoization) | \( O(2^k) \) |
| **Total** | \( O(2^k) \) in worst case |

### **Space Complexity**
| Component | Complexity |
|-----------|------------|
| Graph Storage (Adjacency List) | \( O(k^2) \) |
| SCC Storage | \( O(k) \) |
| Backtracking State | \( O(2^k) \) |
| **Total** | \( O(2^k) \) in worst case |

---
This solution efficiently computes valid shortest common supersequences while ensuring correctness through SCC and cycle constraints, combined with topological sorting for valid ordering validation.


