# Problem Statement & Code A Analysis

## 1. Problem Statement

You are given a string `s` consisting of digits.

Return the number of **substrings** of `s` that are **divisible** by their **non-zero last digit**.

### **Constraints:**
- `1 <= s.length <= 10^5`
- `s` consists of digits only.

### **Examples:**

#### Example 1:
**Input:** `s = "12936"`
**Output:** `11`

#### Example 2:
**Input:** `s = "5701283"`
**Output:** `18`

#### Example 3:
**Input:** `s = "1010101010"`
**Output:** `25`

## 2. Code A Implementation

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        ans = 0
        trivial_digits = {'1', '2', '5'}
        non_trivial = [3, 4, 6, 7, 8, 9]
        dp = {d: {} for d in non_trivial}
        
        for j, ch in enumerate(s):
            x = int(ch)
            if ch in trivial_digits:
                ans += (j + 1)
            for d in non_trivial:
                new_dp = {}
                for r, cnt in dp[d].items():
                    new_r = (r * 10 + x) % d
                    new_dp[new_r] = new_dp.get(new_r, 0) + cnt
                new_r = x % d
                new_dp[new_r] = new_dp.get(new_r, 0) + 1
                dp[d] = new_dp
                if x == d:
                    ans += dp[d].get(0, 0)
        
        return ans
```

## 3. Code A Analysis

### **Approach:**
This approach divides the problem into two cases:
1. **Trivial cases** (`1,2,5` as the last digit):
   - Every substring ending in one of these numbers is valid.
   - The count of such substrings is simply `(j + 1)`, since every substring ending at index `j` is divisible by itself.

2. **Non-trivial cases** (`3,4,6,7,8,9` as the last digit):
   - Uses **dynamic programming with remainder tracking**:
     - Maintains a dictionary `dp[d]` where `d` is the last digit.
     - `dp[d]` stores remainder frequencies while processing `s`.
   - When a new digit `x` is encountered:
     - Each previous remainder `r` is updated as `(r * 10 + x) % d`.
     - The new remainder `new_r` is tracked in `dp[d]`.
     - If `x == d`, valid substrings ending at `j` are counted.

### **Complexity Analysis:**
- **Time Complexity:** `O(6 * n) = O(n)`
  - Each digit is processed in `O(1)`, looping through `6` possible non-trivial digits.
- **Space Complexity:** `O(6 * d) = O(1)`
  - `dp[d]` stores at most `d` keys (since remainder values are between `0` and `d-1`).

### **Why This Code is Accepted (AC)?**
- Uses a **greedy + dynamic approach** to track valid substrings efficiently.
- Instead of iterating through all substrings (`O(n²)`), it tracks **remainder states**.
- Reduces unnecessary recomputation by using **dictionary lookups (`O(1)`)**.

### **Limitations:**
- The dictionary operations may introduce a slight overhead.
- Not the absolute fastest approach compared to solutions using **prefix modulo arrays**.

# Code B & Code C - Optimized and In-Depth Analysis

## 1. Optimized Code B Implementation

After filtering out unused functions (Trie operations, `isPalindrome`, `binarySearch`), the optimized **Code B** becomes:

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        ans = 0
        powz = [1] * 6
        for i in range(1, 6):
            powz[i] = (powz[i-1] * 10) % 7
        
        def modS(x: int) -> int:
            return pow(x, 5, 7)
        
        invpowz = [modS(powz[i]) for i in range(6)]
        
        prefixSum3 = 0
        freq3 = [0, 0, 0]
        freq3[0] = 1  
        
        prefixSum9 = 0
        freq9 = [0]*9
        freq9[0] = 1
        
        prefix7 = 0
        freq7 = [[0]*7 for _ in range(6)]
        freq7[0][0] = 1
        
        for i, ch in enumerate(s):
            d = int(ch)
            
            prefixSum3 = (prefixSum3 + d) % 3
            prefixSum9 = (prefixSum9 + d) % 9
            prefix7 = (prefix7 * 10 + d) % 7
            idx7 = (i + 1) % 6
            
            if d != 0:
                if d in {1,2,5}:
                    ans += (i + 1)
                elif d in {3,6}:
                    ans += freq3[prefixSum3]
                elif d == 9:
                    ans += freq9[prefixSum9]
                elif d == 7:
                    currentRem = prefix7
                    for idx_j in range(6):
                        L = (idx7 - idx_j) % 6
                        neededRem = (currentRem * invpowz[L]) % 7
                        ans += freq7[idx_j][neededRem]
            freq3[prefixSum3] += 1
            freq9[prefixSum9] += 1
            freq7[idx7][prefix7] += 1
        
        return ans
```

### **In-Depth Analysis of Code B**
#### **Approach:**
- Uses **modulo arithmetic** to efficiently check divisibility by `3`, `9`, and `7`.
- Uses **precomputed modular inverses** to optimize calculations for divisibility by `7`.
- Implements **frequency arrays** to store remainder counts for quick lookups.

#### **Key Optimizations:**
1. **Prefix Sum Modulo for 3 and 9:**
   - Tracks the sum of digits modulo `3` and `9`, allowing fast divisibility checks.
   - `freq3` and `freq9` store counts of each remainder.
   
2. **Tracking Prefix Modulo for 7:**
   - Uses modular arithmetic properties for `7`, utilizing a precomputed **modular inverse table** (`invpowz`).
   - This avoids direct division and instead uses modular transformation for efficiency.

3. **Efficient Lookup with Frequency Arrays:**
   - Instead of recomputing for every substring, stores **counts of remainders** in `freq3`, `freq9`, and `freq7`.
   - This ensures quick lookups, reducing redundant calculations.

#### **Complexity Analysis:**
- **Time Complexity:** `O(n)`, as it iterates through `s` once while updating frequency tables in `O(1)`.
- **Space Complexity:** `O(1)`, as only a few fixed-size arrays are used.

---

## 2. Code C Implementation

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        F3 = [0]*(n+1)
        F7 = [0]*(n+1)
        F9 = [0]*(n+1)
        for i, ch in enumerate(s):
            d = int(ch)
            F3[i+1] = (F3[i]*10 + d) % 3
            F7[i+1] = (F7[i]*10 + d) % 7
            F9[i+1] = (F9[i]*10 + d) % 9

        freq3 = [0]*3
        freq9 = [0]*9
        freq3[0] = 1
        freq9[0] = 1

        freq7 = [[0]*7 for _ in range(6)]
        freq7[0][0] = 1

        ans = 0
        for j in range(n):
            d = int(s[j])
            if d == 0:
                continue
            elif d in (1, 2, 5):
                ans += (j + 1)
            elif d in (3, 6):
                ans += freq3[F3[j+1]]
            elif d == 9:
                ans += freq9[F9[j+1]]
            elif d == 7:
                j_idx = j + 1
                T = F7[j_idx]
                cnt = 0
                for r_mod in range(6):
                    bucket = (j_idx - r_mod) % 6
                    X = (T * pow(10, 5 - r_mod, 7)) % 7
                    cnt += freq7[bucket][X]
                ans += cnt
            freq3[F3[j+1]] += 1
            freq9[F9[j+1]] += 1
            freq7[(j+1) % 6][F7[j+1]] += 1
        return ans
```

### **In-Depth Analysis of Code C**
#### **Approach:**
- Similar to **Code B**, but structured differently.
- Uses **precomputed prefix modulo arrays** (`F3`, `F7`, `F9`) instead of updating values on the fly.

#### **Key Optimizations:**
1. **Precomputed Prefix Modulo Arrays:**
   - `F3`, `F7`, `F9` store prefix mod values at each index, enabling efficient lookups.
   - This reduces redundant modulo computations.
   
2. **Tracking Frequency of Remainders:**
   - Maintains `freq3`, `freq9`, and `freq7` for quick lookup and counting.
   - Uses a **bucketed remainder table** for `mod 7` calculations.

3. **Fast Modulo Transformations:**
   - Uses `pow(10, 5 - r_mod, 7)` to efficiently compute modular transformations for `7`.

#### **Complexity Analysis:**
- **Time Complexity:** `O(n)`, iterating through `s` while performing `O(1)` operations.
- **Space Complexity:** `O(n)`, as it precomputes `F3`, `F7`, and `F9` arrays.

---

### **Comparison of Code B and Code C**
| Aspect         | Code B                     | Code C                     |
|---------------|---------------------------|---------------------------|
| **Approach**  | Prefix mod + inverse mod  | Precomputed prefix arrays |
| **Time Complexity** | O(n) | O(n) |
| **Space Complexity** | O(1) | O(n) |
| **Optimized for** | Speed & minimal memory | Readability & structured lookups |

Both **Code B** and **Code C** achieve `O(n)` runtime. **Code B** is slightly faster due to **on-the-fly updates**, while **Code C** is more structured for **precomputed lookups**.

Next, we will analyze **Code D** and **Code E** to explore further optimizations.

# Code D & Code E - Detailed Analysis

## 1. Code D Implementation

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        ans = 0
        cnt = [{} for _ in range(10)]
        ss = [0 for _ in range(10)]
        for c in range(10):
            cnt[c][0] = 1
        
        for c in s:
            val = int(c)
            for i in range(1, 10):
                temp = {}
                for nc in cnt[i]:
                    if (nc * 10) % i not in temp:
                        temp[(nc * 10) % i] = 0
                    temp[(nc * 10) % i] += cnt[i][nc]
                cnt[i] = temp
                ss[i] = (ss[i] * 10 + val) % i
            
            if val != 0:
                ans += cnt[val][ss[val]]
            for i in range(1, 10):
                if ss[i] not in cnt[i]:
                    cnt[i][ss[i]] = 0
                cnt[i][ss[i]] += 1
        
        return ans
```

### **Analysis of Code D**
#### **Approach:**
- Uses **modulo tracking** for divisibility checks for each possible last digit (`1-9`).
- Maintains a **dictionary-based DP structure** (`cnt[i]`) for efficient remainder counting.
- Iterates through each digit and updates remainder states.

#### **Key Optimizations:**
1. **Dictionary-based DP:**
   - Each `cnt[i]` stores `{remainder -> count}` to track valid substring remainders dynamically.
   - Avoids recomputing modulo for each substring.
   
2. **Dynamic Remainder Updates:**
   - Each remainder is **multiplied by 10 and updated** to track how new digits affect divisibility.
   - This ensures only necessary updates are performed.

#### **Complexity Analysis:**
- **Time Complexity:** `O(n)`, as each digit is processed once.
- **Space Complexity:** `O(1)`, as only `O(10 × remainder_count)` dictionary entries are maintained.

---

## 2. Code E Implementation

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        digits = [int(ch) for ch in s]

        P_mod = {}
        for d in range(1, 10):
            P = [0] * (n + 1)
            for i in range(n):
                P[i + 1] = (P[i] * 10 + digits[i]) % d
            P_mod[d] = P

        ans = 0

        for d in (1, 2, 5):
            for j in range(n):
                if digits[j] == d:
                    ans += (j + 1)
        
        for d in (3, 9):
            P = P_mod[d]
            freq = [0] * d
            freq[P[0]] = 1
            for j in range(n):
                if digits[j] == d:
                    ans += freq[P[j + 1]]
                freq[P[j + 1]] += 1
        
        return ans
```

### **Analysis of Code E**
#### **Approach:**
- Uses **precomputed prefix modulo arrays** (`P_mod[d]` for each `d` from `1` to `9`).
- Processes digits efficiently using **lookup tables** for modulo frequency counts.
- Each modulo `d` has its **own lookup table**, ensuring quick checks.

#### **Key Optimizations:**
1. **Precomputed Prefix Modulo Arrays:**
   - Stores modulo results in `P_mod[d]`, avoiding repeated calculations.
   - Enables quick lookup of any substring remainder.
   
2. **Efficient Counting with Frequency Arrays:**
   - Uses `freq[d]` to track occurrences of each remainder modulo `d`.
   - Avoids recomputation by storing previously seen values.

#### **Complexity Analysis:**
- **Time Complexity:** `O(n)`, as each digit is processed once per divisor.
- **Space Complexity:** `O(n)`, due to storage of `P_mod[d]` for each divisor `1-9`.

---

### **Comparison of Code D and Code E**
| Aspect         | Code D                     | Code E                     |
|---------------|---------------------------|---------------------------|
| **Approach**  | Dictionary-based DP       | Precomputed prefix arrays  |
| **Time Complexity** | O(n) | O(n) |
| **Space Complexity** | O(1) | O(n) |
| **Optimized for** | Memory efficiency | Lookup efficiency |

Both **Code D** and **Code E** achieve `O(n)` runtime. **Code D** is more memory-efficient due to dynamic dictionary updates, while **Code E** is optimized for **fast lookups** using precomputed prefix arrays.

Next, we will explore the final comparison and best balance between time and space complexity.

# Detailed Complexity Analysis of Code Solutions

## 1. Understanding Code Complexity

In this section, we analyze how different parts of the provided code solutions contribute to reducing **time complexity** and **space complexity**. We also discuss the underlying concepts that optimize these aspects.

---

## 2. Time Complexity Breakdown

Each code solution follows a general structure where it processes a string `s` of length `n`. Below is a breakdown of **which parts of the code improve time complexity**:

### **Key Optimizations for Reducing Time Complexity**
| Optimization Technique | Codes Implementing It | Explanation |
|------------------------|----------------------|-------------|
| **Prefix Sum Modulo** | Code B, C, E | Instead of checking each substring, store prefix modulo results to check divisibility in O(1). |
| **Modulo Frequency Array** | Code B, C, E | Instead of recomputing previous results, maintain an array to store the count of each modulo value. |
| **Dynamic Dictionary Updates** | Code A, D | Maintains only active remainders instead of storing all previous states, reducing redundant computations. |
| **Precomputed Modulo Inverses** | Code B | Uses precomputed values to avoid repeated expensive modular calculations. |
| **Avoiding Nested Loops** | All | Ensures that for each character in `s`, operations remain O(1) instead of O(n). |

### **How Each Code Achieves O(n) Time Complexity**
- **Code A & D:** Utilize dictionaries to dynamically track remainder frequencies. Instead of iterating over all substrings, it efficiently updates states.
- **Code B & C:** Precompute modulo values and store them in lookup tables (`freq3`, `freq9`, `freq7`), avoiding recalculations.
- **Code E:** Uses precomputed **prefix modulo arrays** to allow direct lookups, ensuring that divisibility checks happen in O(1) time for each `j`.

#### **Expensive Operations to Avoid**
- **Brute Force (O(n²)):** Checking all substrings directly is too slow.
- **Repeated Modulo Computation:** Using a lookup table (as in Code B, C, E) speeds this up significantly.
- **Inefficient Dictionary Growth:** In Code A & D, we need to ensure dictionaries remain small to keep O(1) insertions.

---

## 3. Space Complexity Breakdown

Each solution also implements **memory optimizations** to avoid excessive storage. Below is a breakdown of **which parts of the code improve space complexity**:

### **Key Optimizations for Reducing Space Complexity**
| Optimization Technique | Codes Implementing It | Explanation |
|------------------------|----------------------|-------------|
| **Using Fixed-Size Arrays** | Code B, C, E | Uses lookup tables (`freq`) to store modulo frequencies instead of dynamically growing dictionaries. |
| **Avoiding Large Prefix Arrays** | Code A, D | Uses dictionaries to track only necessary remainders instead of storing every possible state. |
| **Modular Storage for Prefixes** | Code C, E | Instead of storing all substrings, only stores modulo results per divisor, reducing space usage from O(n²) to O(n). |
| **Rolling Remainders** | Code D | Updates remainder dynamically, avoiding storing all possible prefix states. |

### **How Each Code Achieves O(n) or O(1) Space Complexity**
- **Code A & D:** Utilize dictionaries that only store active remainder states (`dp[d]`), avoiding large memory allocation.
- **Code B & C:** Use **fixed-size arrays** (`freq3`, `freq9`, `freq7`), ensuring predictable and small memory usage.
- **Code E:** Stores **prefix mod arrays**, leading to O(n) space complexity but with a fast lookup tradeoff.

#### **Expensive Memory Operations to Avoid**
- **Storing All Substrings (O(n²)):** Directly storing each substring for verification is not feasible.
- **Growing Dictionaries Too Much (O(n)):** If `cnt[i]` grows too large (Code D), it may lead to performance degradation.
- **Allocating Large Arrays (O(n) vs. O(1)):** Code C and E use controlled O(n) arrays, while Code B optimizes further with O(1) storage.

---

## 4. Balanced Approach: Time vs. Space Trade-offs
While optimizing for time and space, we often have to make trade-offs:
- **Memory-efficient solutions (Code A, D):** Use dictionaries instead of large arrays.
- **Fast solutions (Code B, C, E):** Use precomputed tables and modular inverses to speed up checks.
- **Balanced approach (Code E):** Uses O(n) space but ensures near O(1) lookups for fast execution.

### **Choosing the Best Approach Based on Constraints**
| Scenario | Best Approach | Explanation |
|----------|--------------|-------------|
| Large `n` (10⁵) but limited memory | Code A, D | Uses dynamic dictionaries to limit space usage. |
| Large `n` but speed is top priority | Code B, C, E | Precomputed values allow O(n) time with fast lookups. |
| Balanced approach for general use | Code E | Uses O(n) space but ensures maximum efficiency in lookups. |

---

## 5. Conclusion
- **For low-memory environments**, prefer **Code A or D**.
- **For fast execution**, prefer **Code B, C, or E**.
- **In real-world applications**, if memory is available, **Code E** is the best choice due to its structured lookup system and O(n) efficiency.

This analysis provides a clear understanding of how different implementations balance **time complexity** and **space complexity** effectively.


