import pytest
from valid_sudoku import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "board, expected",
    [
        (
            [
                ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                [".", "9", "8", ".", ".", ".", ".", "6", "."],
                ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                [".", "6", ".", ".", ".", ".", "2", "8", "."],
                [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                [".", ".", ".", ".", "8", ".", ".", "7", "9"]
            ],
            True,
        ),
        (
            [
                ["8", "3", ".", ".", "7", ".", ".", ".", "."],
                ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                [".", "9", "8", ".", ".", ".", ".", "6", "."],
                ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                [".", "6", ".", ".", ".", ".", "2", "8", "."],
                [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                [".", ".", ".", ".", "8", ".", ".", "7", "9"]
            ],
            False,
        )
    ],
)
def test_is_valid_sudoku(solution, board, expected):
    result = solution.isValidSudoku(board)
    assert result == expected, f"Failed for board: {board}"

def test_benchmark_is_valid_sudoku(solution):
    """
    Benchmark the `isValidSudoku` function with large input.
    """
    board = [["."] * 9 for _ in range(9)]  # Empty Sudoku board
    import time
    start_time = time.time()
    for _ in range(1000):  # Run the function multiple times to benchmark
        solution.isValidSudoku(board)
    duration = time.time() - start_time
    print(f"Benchmark completed in {duration:.6f} seconds.")

