# Special Substring of Length K

## Problem Statement
Given a string `s` and an integer `k`, determine if there exists a substring of length exactly `k` in `s` that satisfies the following conditions:
- The substring consists of only one distinct character (e.g., `"aaa"` or `"bbb"`).
- If there is a character immediately before the substring, it must be different from the character in the substring.
- If there is a character immediately after the substring, it must also be different from the character in the substring.

Return `true` if such a substring exists. Otherwise, return `false`.

### Example 1:
**Input:**
```plaintext
s = "aaabaaa", k = 3
```
**Output:**
```plaintext
true
```
**Explanation:** The substring `"aaa"` satisfies the conditions.

### Example 2:
**Input:**
```plaintext
s = "abc", k = 2
```
**Output:**
```plaintext
false
```

## Problem Analysis
This problem requires finding a contiguous substring of length `k` that consists of the same character and is not adjacent to the same character outside its range. To analyze:

1. **Identifying the Substring:**
   - A substring of length `k` needs to be checked within the given string.
   - The characters in this substring should be identical.

2. **Boundary Conditions:**
   - If `k` is greater than the length of the string, return `false` immediately.
   - If a valid substring is found, check its surrounding characters (if they exist) to ensure they are different.

3. **Optimization Considerations:**
   - Instead of checking every possible substring naively, we can iterate through the string efficiently while maintaining minimal additional computations.

## Code Instructions
1. Convert the string into a character vector for easier indexing.
2. Iterate over possible starting indices of substrings of length `k`.
3. Check if all characters in the substring are identical.
4. Ensure that the character before and after the substring (if they exist) is different from the repeated character inside the substring.
5. Return `true` if such a substring is found; otherwise, return `false`.

## Pseudocode
```plaintext
FUNCTION has_special_substring(s, k):
    CONVERT s TO char_array
    n = LENGTH(s)
    IF k > n:
        RETURN false
    FOR i FROM 0 TO n - k:
        IF all characters in s[i:i+k] are the same:
            IF (i == 0 OR s[i-1] != s[i]) AND (i+k == n OR s[i+k] != s[i]):
                RETURN true
    RETURN false
```

## Python Implementation
```python
def has_special_substring(s: str, k: int) -> bool:
    n = len(s)
    if k > n:
        return False
    
    for i in range(n - k + 1):
        if all(c == s[i] for c in s[i:i + k]):
            if (i == 0 or s[i - 1] != s[i]) and (i + k == n or s[i + k] != s[i]):
                return True
    return False
```

## Rust Implementation
```rust
pub struct Solution;

impl Solution {
    pub fn has_special_substring(s: String, k: i32) -> bool {
        if k < 1 {
            return false;
        }
        let k = k as usize;
        
        let chars: Vec<char> = s.chars().collect();
        let n = chars.len();
        
        if k > n {
            return false;
        }
        
        for i in 0..=n.saturating_sub(k) {
            // Check if all characters in the substring are the same
            if chars[i..i + k].iter().all(|&c| c == chars[i]) {
                // Check boundary conditions
                if (i == 0 || chars[i - 1] != chars[i]) && (i + k == n || chars[i + k] != chars[i]) {
                    return true;
                }
            }
        }
        false
    }
}
```

## Complexity Analysis
- **Time Complexity:** \(O(n)\)
  - We iterate over the string once and check a substring of length `k` at each index.
  - Checking if all characters are the same within a substring of `k` takes \(O(k)\), but can be optimized by tracking the character match count.
  - The boundary checks take constant time \(O(1)\).

- **Space Complexity:** \(O(1)\)
  - The algorithm only uses a few additional variables for tracking indices and conditions, leading to constant space usage beyond the input string.
