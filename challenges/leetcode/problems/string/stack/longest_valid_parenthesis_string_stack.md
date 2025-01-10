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
# Function to find the longest valid parentheses substring
def longest_valid_parentheses(s):
    stack = [-1]  # Initialize stack with base index
    max_len = 0   # To store the maximum length of valid parentheses

    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)  # Push the index of '(' onto the stack
        else:
            stack.pop()  # Pop the top index
            if not stack:
                # If stack is empty, push the current index as base reference
                stack.append(i)
            else:
                # Calculate length of current valid substring
                max_len = max(max_len, i - stack[-1])
    
    return max_len

# Example Usage:
print(longest_valid_parentheses("(()"))        # Output: 2
print(longest_valid_parentheses(")()())"))    # Output: 4
print(longest_valid_parentheses(""))          # Output: 0
```

---

# Code Explanation

### Step 1: Initialize the Stack and Variables
```python
stack = [-1]  # Initialize stack with base index
max_len = 0   # To store the maximum length of valid parentheses
```
- The stack is initialized with `-1` to handle edge cases where the valid parentheses start from the beginning of the string.
- `max_len` keeps track of the maximum length of valid parentheses substring found during the iteration.

---

### Step 2: Iterate Over the String
```python
for i, char in enumerate(s):
```
- Using `enumerate(s)` allows simultaneous access to the index (`i`) and character (`char`) of the string.

---

### Step 3: Push Opening Parentheses
```python
if char == '(':
    stack.append(i)  # Push the index of '(' onto the stack
```
- If the current character is `'('`, its index is pushed onto the stack to keep track of unmatched opening parentheses.

---

### Step 4: Handle Closing Parentheses
```python
else:
    stack.pop()  # Pop the top index
    if not stack:
        # If stack is empty, push the current index as base reference
        stack.append(i)
    else:
        # Calculate length of current valid substring
        max_len = max(max_len, i - stack[-1])
```
- For `')'`, the top of the stack is popped.
- If the stack becomes empty after popping, the current index (`i`) is pushed as a base reference for future calculations.
- If the stack is not empty, the length of the current valid substring is calculated as `i - stack[-1]`.
- `max_len` is updated with the maximum value between its current value and the newly calculated length.

---

### Step 5: Return the Result
```python
return max_len
```
- After iterating through the string, `max_len` contains the length of the longest valid parentheses substring.

---

# Complexity Analysis

- **Time Complexity:** `O(n)`
  - Each character in the string is processed once (pushed/popped from the stack).
- **Space Complexity:** `O(n)`
  - In the worst case, the stack can store all indices of unmatched parentheses.

