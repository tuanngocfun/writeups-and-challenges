# Problem Statement

Given a string containing just the characters `(` and `)`, return the length of the longest valid (well-formed) parentheses substring.

### Examples:

**Example 1:**
```
Input: s = "(()"
Output: 2
Explanation: The longest valid parentheses substring is "()".
```

**Example 2:**
```
Input: s = ")()())"
Output: 4
Explanation: The longest valid parentheses substring is "()()".
```

**Example 3:**
```
Input: s = ""
Output: 0
```

### Constraints:

- `0 <= s.length <= 3 * 10^4`
- `s[i]` is either `(` or `)`.

---

# Full Code Solution

```python
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        left, right = 0, 0
        max_len = 0

        # Left-to-right pass
        for char in s:
            if char == '(':
                left += 1
            else:
                right += 1
            if left == right:
                max_len = max(max_len, 2 * right)
            elif right > left:  # Reset if right parentheses exceed left
                left = right = 0

        # Right-to-left pass
        left, right = 0, 0
        for char in reversed(s):
            if char == ')':
                right += 1
            else:
                left += 1
            if left == right:
                max_len = max(max_len, 2 * left)
            elif left > right:  # Reset if left parentheses exceed right
                left = right = 0

        return max_len
```

---

# Code Explanation

### Step 1: Initialize Variables
```python
left, right = 0, 0
max_len = 0
```
- `left` and `right` count the number of `(` and `)` parentheses encountered during traversal.
- `max_len` tracks the maximum length of valid parentheses.

---

### Step 2: Left-to-Right Pass
```python
for char in s:
    if char == '(':
        left += 1
    else:
        right += 1
    if left == right:
        max_len = max(max_len, 2 * right)
    elif right > left:
        left = right = 0
```
- Iterate over the string from left to right.
- Increment `left` for `(` and `right` for `)`.
- When `left == right`, a valid substring is found, and its length (`2 * right`) updates `max_len`.
- Reset `left` and `right` to `0` if `right > left` (more `)` than `(`), as the substring is no longer valid.

---

### Step 3: Right-to-Left Pass
```python
left, right = 0, 0
for char in reversed(s):
    if char == ')':
        right += 1
    else:
        left += 1
    if left == right:
        max_len = max(max_len, 2 * left)
    elif left > right:
        left = right = 0
```
- Iterate over the string in reverse (right to left).
- Increment `right` for `)` and `left` for `(`.
- When `left == right`, a valid substring is found, and its length (`2 * left`) updates `max_len`.
- Reset `left` and `right` to `0` if `left > right` (more `(` than `)`), as the substring is no longer valid.

---

### Step 4: Return the Result
```python
return max_len
```
- After both passes, `max_len` contains the length of the longest valid parentheses substring.

---

# Complexity Analysis

- **Time Complexity:** `O(n)`
  - The string is traversed twice (left-to-right and right-to-left).
- **Space Complexity:** `O(1)`
  - Only integer variables (`left`, `right`, `max_len`) are used; no extra data structures are required.

