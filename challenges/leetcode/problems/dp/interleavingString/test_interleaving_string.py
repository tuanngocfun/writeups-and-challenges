import pytest
from interleaving_string import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "s1, s2, s3, expected",
    [
        ("aabcc", "dbbca", "aadbbcbcac", True),  # Case 1: Valid interleaving
        ("aabcc", "dbbca", "aadbbbaccc", False),  # Case 2: Invalid interleaving
        ("", "", "", True),  # Case 3: All empty strings
        ("a", "b", "ab", True),  # Case 4: Simple valid interleaving
        ("a", "b", "ba", True),  # Case 5: Simple valid interleaving (reverse order)
        ("abc", "def", "adbcef", True),  # Case 6: Mixed interleaving
    ],
)
def test_is_interleave(solution, s1, s2, s3, expected):
    result = solution.isInterleave(s1, s2, s3)
    assert result == expected, f"Failed for inputs: s1={s1}, s2={s2}, s3={s3}"

def test_benchmark_is_interleave(solution):
    """
    Benchmark the `isInterleave` function with medium-sized input.
    """
    s1 = "a" * 100
    s2 = "b" * 100
    s3 = "a" * 100 + "b" * 100  # Valid interleaving of s1 and s2
    import time
    start_time = time.time()
    for _ in range(10):  # Run the function multiple times to benchmark
        solution.isInterleave(s1, s2, s3)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")

