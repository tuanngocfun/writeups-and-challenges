import pytest
from maximal_square import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "matrix, expected",
    [
        (
            [
                ["1", "0", "1", "0", "0"],
                ["1", "0", "1", "1", "1"],
                ["1", "1", "1", "1", "1"],
                ["1", "0", "0", "1", "0"]
            ],
            4,  # 2x2 square
        ),
        (
            [
                ["0", "1"],
                ["1", "0"]
            ],
            1,  # Single 1x1 square
        ),
        (
            [
                ["0", "0", "0"],
                ["0", "0", "0"],
                ["0", "0", "0"]
            ],
            0,  # No square possible
        ),
        (
            [
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"],
                ["1", "1", "1", "1"]
            ],
            16,  # Entire 4x4 grid is a square
        )
    ],
)
def test_maximal_square(solution, matrix, expected):
    result = solution.maximalSquare(matrix)
    assert result == expected, f"Failed for matrix: {matrix}"

def test_benchmark_maximal_square(solution):
    """
    Benchmark the `maximalSquare` function with large input.
    """
    matrix = [["1"] * 50 for _ in range(50)]  # Large 50x50 grid with all 1s
    import time
    start_time = time.time()
    for _ in range(100):  # Run the function multiple times to benchmark
        solution.maximalSquare(matrix)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")

