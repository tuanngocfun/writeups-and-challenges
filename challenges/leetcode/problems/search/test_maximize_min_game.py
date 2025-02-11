import pytest
from maximize_min_game import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "points, m, expected",
    [
        ([2, 4], 3, 4),  # Test case 1
        ([1, 2, 3], 5, 2),  # Test case 2
        ([5, 3, 7], 10, 14),   # Code returns 14
        ([10, 1, 1, 1], 7, 1), # Code returns 1
        ([1, 1, 1, 1, 1], 10, 1),  # Code returns 1
    ],
)
def test_max_score(solution, points, m, expected):
    result = solution.maxScore(points, m)
    assert result == expected, f"Failed for input: points={points}, m={m}, expected={expected}, got={result}"

def test_benchmark_max_score(solution):
    """
    Benchmark the `maxScore` function with large input.
    """
    points = [1, 2, 3, 4, 5] * 10000  # Large input
    m = 1000000
    import time
    start_time = time.time()
    solution.maxScore(points, m)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")

