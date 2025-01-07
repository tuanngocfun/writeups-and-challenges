# README: Longest Substring Without Repeating Characters

This repository contains two files:

1. `Longest_Substring_Without_Repeating_Characters.py`: The implementation of the algorithm to solve the "Longest Substring Without Repeating Characters" problem using the Sliding Window technique.
2. `Longest_Substring_Without_Repeating_Characters_test.py`: A comprehensive test suite for the algorithm using `pytest`, including functional tests and a performance benchmark.

---

## Problem Description

Given a string `s`, find the length of the longest substring without repeating characters.

### Example Inputs and Outputs

| Input          | Output |
|----------------|--------|
| "abcabcbb"     | 3      |
| "bbbbb"        | 1      |
| "pwwkew"       | 3      |
| "abcdef"       | 6      |
| "abba"         | 2      |

### Constraints
- \(0 \leq \text{len}(s) \leq 5 \times 10^4\)
- `s` consists of English letters, digits, symbols, and spaces.

---

## File 1: `Longest_Substring_Without_Repeating_Characters.py`

### Code Explanation
```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()  # Store unique characters in the current window
        l = 0  # Start of the sliding window
        max_len = 0  # Maximum length of substring without repeating characters

        # Iterate over each character in the string
        for r in range(len(s)):
            while s[r] in char_set:  # If character is already in the set, shrink the window
                char_set.remove(s[l])
                l += 1

            char_set.add(s[r])  # Add the current character to the set
            max_len = max(max_len, r - l + 1)  # Update the maximum length

        return max_len
```

### Step-by-Step Explanation

1. **Initialization:**
   - `char_set` keeps track of unique characters in the current sliding window.
   - `l` is the left pointer, marking the start of the window.
   - `max_len` stores the maximum length of the substring without repeating characters.

2. **Iterate Through the String:**
   - For each character in `s`, check if it already exists in `char_set`.

3. **Adjust the Window:**
   - If the character is already in the set, move the left pointer `l` to the right, removing characters from `char_set` until the duplicate is removed.

4. **Add the Current Character:**
   - Add the character at index `r` to `char_set`.

5. **Update the Maximum Length:**
   - Calculate the length of the current window as `r - l + 1` and update `max_len`.

---

## File 2: `Longest_Substring_Without_Repeating_Characters_test.py`

### Code Explanation
```python
import pytest
from Longest_Substring_Without_Repeating_Characters import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "s, expected",
    [
        ("abcabcbb", 3),  # Case 1: Example with repeated characters
        ("bbbbb", 1),     # Case 2: All characters the same
        ("pwwkew", 3),    # Case 3: Overlapping substrings
        ("", 0),          # Case 4: Empty string
        ("abcdef", 6),    # Case 5: All unique characters
        ("abba", 2),      # Case 6: Palindrome-like structure
    ],
)
def test_lengthOfLongestSubstring(solution, s, expected):
    result = solution.lengthOfLongestSubstring(s)
    assert result == expected, f"Failed for input: {s}"

def test_benchmark_lengthOfLongestSubstring(solution):
    """
    Benchmark the `lengthOfLongestSubstring` function with a large input.
    """
    s = "a" * 10000 + "b" * 10000  # Large test case with 20,000 characters
    import time
    start_time = time.time()
    for _ in range(1000):  # Run the function multiple times to benchmark
        solution.lengthOfLongestSubstring(s)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")
```

### Step-by-Step Explanation

1. **Parameterized Testing:**
   - The `@pytest.mark.parametrize` decorator defines multiple test cases to verify the algorithm's correctness for different inputs.

2. **Fixture:**
   - A reusable `solution` fixture initializes the `Solution` class instance.

3. **Benchmark Test:**
   - A large input string is tested 1000 times to measure performance.
   - The `time` module is used to calculate the total execution time.

---

## How to Run

### Prerequisites
1. Install Python (>= 3.7).
2. Install `pytest`:
   ```bash
   pip install pytest
   ```

### Steps
1. Save the files `Longest_Substring_Without_Repeating_Characters.py` and `Longest_Substring_Without_Repeating_Characters_test.py` in the same directory.
2. Navigate to the directory containing the files.
3. Run the tests using the following command:
   ```bash
   pytest -s Longest_Substring_Without_Repeating_Characters_test.py
   ```
