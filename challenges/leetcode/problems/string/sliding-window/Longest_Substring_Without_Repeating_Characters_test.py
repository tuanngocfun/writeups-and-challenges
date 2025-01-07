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

