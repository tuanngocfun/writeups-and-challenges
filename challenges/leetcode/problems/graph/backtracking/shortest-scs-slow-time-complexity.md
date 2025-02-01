# 3435. Frequencies of Shortest Supersequences

## Problem Statement

You are given an array of strings words. Find all shortest common supersequences (SCS) of words that are not **permutations** of each other.

A **shortest common supersequence** is a string of minimum length that contains each string in words as a **subsequence**.

Return a **2D array of integers** freqs that represents all the SCSs. Each freqs[i] is an array of size 26, representing the frequency of each letter in the lowercase English alphabet for a single SCS. You may return the frequency arrays in any order.

---

## Examples

### Example 1

**Input:**

```python
words = ["ab", "ba"]
```

**Output:**

```python
[[1,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 [2,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
```

**Explanation:**
The two SCSs are "aba" and "bab". The output is the letter frequencies for each one.

### Example 2

**Input:**

```python
words = ["aa", "ac"]
```

**Output:**

```python
[[2,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
```

**Explanation:**
The two SCSs are "aac" and "aca". Since they are permutations of each other, keep only "aac".

### Example 3

**Input:**

```python
words = ["aa", "bb", "cc"]
```

**Output:**

```python
[[2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
```

**Explanation:**
"aabbcc" and all its permutations are SCSs.

---

## Constraints

- 1 <= words.length <= 256
- words[i].length == 2
- All strings in words will altogether be composed of no more than 16 unique lowercase letters.
- All strings in words are unique.

---

## **Efficient (Accepted) Solution Explanation**

### **Step-by-step Explanation**

1. **Build a directed graph**:
   - Convert the words into directed edges between their first and second letters.
   - Maintain a set of unique letters.

2. **Identify minimal modifications to break cycles**:
   - Find the smallest set of letters that, if duplicated, will break all cycles.
   - Test increasing subset sizes starting from 0 until a valid solution is found.

3. **Generate frequency arrays**:
   - Construct a frequency table based on chosen duplicates.
   - Return all minimal valid solutions.

### **Pseudocode**

```python
from typing import List
from collections import defaultdict
from itertools import combinations

class Solution:
    def supersequences(self, bigrams: List[str]) -> List[List[int]]:
        edges = [[ord(u) - ord('a'), ord(v) - ord('a')] for u, v in bigrams]
        nodes = {x for uv in edges for x in uv}

        for length in range(len(nodes) + 1):
            good_doubles = []
            for doubles in combinations(nodes, length):
                adj = [[] for _ in range(26)]
                for u, v in edges:
                    if u not in doubles and v not in doubles:
                        adj[u].append(v)
                if not has_cycle(adj):
                    good_doubles.append(doubles)

            if good_doubles:
                break
                
        ans = []
        for doubles in good_doubles:
            row = [0] * 26
            for x in nodes: row[x] = 1
            for y in doubles: row[y] = 2
            ans.append(row)
        return ans

NEW, VISITING, DONE = range(3)

def has_cycle(adj):
    color = defaultdict(int)
    def dfs(node):
        if color[node] != NEW:
            return color[node] == VISITING
        color[node] = VISITING
        if any(dfs(nei) for nei in adj[node]):
            return True
        color[node] = DONE
        return False

    return any(dfs(u) for u in range(len(adj)))
```

### **Time Complexity Analysis**
- **Cycle Detection:** `O(V + E) = O(26 + 26²)` in the worst case.
- **Subset Enumeration:** Exponential in the number of unique letters, but stops early due to pruning.

---

## **Inefficient (TLE) Solution Explanation**

### **Step-by-step Explanation**

1. **Identify unique letters**:
   - Create a mapping of letters to indices.

2. **Build adjacency lists**:
   - Construct a directed graph.

3. **Enumerate all simple cycles**:
   - Use Johnson’s algorithm to explicitly list all cycles.

4. **Backtrack over letter frequencies**:
   - Try all `{1, 2}` assignments ensuring cycle constraints are met.

### **Pseudocode**

```python
class Solution(object):
    def supersequences(self, words):
        # Johnson’s cycle enumeration
        # Backtracking frequency assignment
```

### **Time Complexity Analysis**
- **Johnson’s cycle enumeration:** `O(2^k * k^3)`, where `k ≤ 16`.
- **Backtracking:** `O(2^k)`, which is exponential and results in TLE.

---

## **Comparison Table**

| Feature                | Accepted Solution | TLE Solution |
|------------------------|------------------|--------------|
| Uses Cycle Detection  | ✅ Simple DFS    | ❌ Enumerates all |
| Enumerates Cycles     | ❌ No            | ✅ Yes |
| Uses Backtracking     | ❌ No            | ✅ Yes |
| Time Complexity       | `O(V + E)`       | `O(2^k * k^3)` |
| Handles Large Inputs  | ✅ Yes           | ❌ No |

