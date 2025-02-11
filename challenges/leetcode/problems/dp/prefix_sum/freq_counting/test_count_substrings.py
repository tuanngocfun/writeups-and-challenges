import pytest
from count_substrings import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "s, expected",
    [
        ("12936", 11),  # Case 1: Basic test case
        ("5701283", 18),  # Case 2: Various digits with different divisibility
        ("1010101010", 25),  # Case 3: Only substrings ending in '1' count
        ("1", 1),  # Case 4: Single character
        ("2222", 10),  # Case 5: All numbers divisible by 2
        ("999999", 21),  # Case 6: Multiple divisibility by 9
        ("444", 6),  # Case 7: Multiple of 4 verification
        ("7777777", 28),  # Case 8: Divisibility by 7 test
    ],
)
def test_count_substrings(solution, s, expected):
    result = solution.countSubstrings(s)
    assert result == expected, f"Failed for input: s={s}, expected={expected}, got={result}"

def test_benchmark_count_substrings(solution):
    """
    Benchmark the `countSubstrings` function with large input.
    """
    s = "123456789" * 10000  # Large input string
    import time
    start_time = time.time()
    solution.countSubstrings(s)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")

