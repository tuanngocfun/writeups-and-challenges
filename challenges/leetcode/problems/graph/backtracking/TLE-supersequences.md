# TLE Solution for 3435. Frequencies of Shortest Supersequences

## **Time Limit Exceeded (TLE) Explanation**

### **Code Implementation**

```python
class Solution(object):
    def supersequences(self, words):
        from string import ascii_lowercase
        
        # 1) Identify distinct letters
        letters_set = set()
        for w in words:
            letters_set.update(w)
        letters_list = sorted(letters_set)
        k = len(letters_list)
        letter_to_idx = {c: i for i,c in enumerate(letters_list)}

        # 2) Build adjacency and track self-loops
        adj = [[] for _ in range(k)]
        same = [False]*k  # same[i]=True if "xx" appears => freq[i]>=2
        
        for w in words:
            x = letter_to_idx[w[0]]
            y = letter_to_idx[w[1]]
            if x == y:
                same[x] = True
            else:
                adj[x].append(y)

        # 3) Enumerate *all* simple cycles (Johnson’s algorithm)
        all_cycles = self.find_all_cycles(adj)
        
        unique_cycles = []
        seen = set()
        for cyc in all_cycles:
            scyc = tuple(sorted(cyc))
            if scyc not in seen:
                seen.add(scyc)
                unique_cycles.append(cyc)

        # 4) Backtracking freq in {1,2}, forcing 2 if same[i]
        min_sum = [float('inf')]
        solutions = []

        def backtrack(i, freq, cur_sum):
            if cur_sum > min_sum[0]:
                return
            if i == k:
                for cyc in unique_cycles:
                    ssum = sum(freq[v] for v in cyc)
                    if ssum < len(cyc) + 1:
                        return
                
                if cur_sum < min_sum[0]:
                    min_sum[0] = cur_sum
                    del solutions[:]
                if cur_sum == min_sum[0]:
                    solutions.append(freq[:])
                return

            if same[i]:
                freq[i] = 2
                backtrack(i+1, freq, cur_sum+2)
                freq[i] = 0
            else:
                freq[i] = 1
                backtrack(i+1, freq, cur_sum+1)
                freq[i] = 0
                freq[i] = 2
                backtrack(i+1, freq, cur_sum+2)
                freq[i] = 0

        freq_arr = [0]*k
        backtrack(0, freq_arr, 0)

        # Convert solutions to 26-length frequency arrays
        ans = []
        for sol in solutions:
            row = [0]*26
            for i, val in enumerate(sol):
                row[ord(letters_list[i]) - ord('a')] = val
            ans.append(row)
        return ans

    def find_all_cycles(self, adj):
        n = len(adj)
        blocked = [False]*n
        blocked_map = [[] for _ in range(n)]
        stack = []
        result = []

        def circuit(v, start):
            f = False
            stack.append(v)
            blocked[v] = True
            for w in adj[v]:
                if w < start:
                    continue
                if w == start:
                    result.append(stack[:])
                    f = True
                elif not blocked[w]:
                    if circuit(w, start):
                        f = True
            if f:
                unblock(v)
            else:
                for w in adj[v]:
                    if w < start:
                        continue
                    if v not in blocked_map[w]:
                        blocked_map[w].append(v)
            stack.pop()
            return f

        def unblock(u):
            blocked[u] = False
            while blocked_map[u]:
                w = blocked_map[u].pop()
                if blocked[w]:
                    unblock(w)

        for start in range(n):
            for i in range(start, n):
                blocked[i] = False
                blocked_map[i] = []
            stack[:] = []
            circuit(start, start)
        return result
```

---

## **Why This Solution is TLE**

### **1. Johnson’s Algorithm for Cycle Detection is Expensive**
- The `find_all_cycles` method explicitly finds all simple cycles.
- Johnson’s algorithm has a worst-case complexity of `O(2^k * k^3)`, which is infeasible for large values of `k` (up to 16 in the problem constraints).

### **2. Backtracking is Exponential**
- The `backtrack` function iterates through all possible frequency assignments (`1 or 2`) for up to 16 letters.
- This results in a search space of `O(2^k)`, leading to exponential time complexity.
- For large values of `k`, this approach quickly becomes intractable.

### **Comparison with Accepted Solution**

| Feature                | Accepted Solution | TLE Solution |
|------------------------|------------------|--------------|
| Uses Cycle Detection  | ✅ Simple DFS    | ❌ Enumerates all |
| Enumerates Cycles     | ❌ No            | ✅ Yes |
| Uses Backtracking     | ❌ No            | ✅ Yes |
| Time Complexity       | `O(V + E)`       | `O(2^k * k^3)` |
| Handles Large Inputs  | ✅ Yes           | ❌ No |

### **Key Takeaways**
- The accepted solution avoids explicit cycle enumeration, leveraging a **simple DFS-based cycle detection** instead.
- The TLE solution **computes all cycles**, which leads to an explosion in runtime.
- The backtracking step in the TLE solution is **exponential**, while the accepted solution avoids this through a **greedy structural modification** approach.

### **Final Conclusion**
- The TLE solution **fails for large inputs** due to `O(2^k * k^3)` complexity.
- The **accepted solution is significantly more efficient**, using `O(V + E)`, allowing it to handle large test cases smoothly.

