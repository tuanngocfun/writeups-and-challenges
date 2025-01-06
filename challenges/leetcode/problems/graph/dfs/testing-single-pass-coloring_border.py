import sys
import pytest
from single_pass_approach_coloring_border import Solution as SinglePassApproach

# Increase recursion limit
sys.setrecursionlimit(100000)

# Define the test cases
test_cases = [
    {
        "name": "Case 1: Simple grid",
        "grid": [[1, 1], [1, 2]],
        "row": 0,
        "col": 0,
        "color": 3,
        "expected": [[3, 3], [3, 2]],
    },
    {
        "name": "Case 2: Grid with multiple components",
        "grid": [[1, 2, 2], [2, 3, 2]],
        "row": 0,
        "col": 1,
        "color": 3,
        "expected": [[1, 3, 3], [2, 3, 3]],
    },
    {
        "name": "Case 3: Larger grid with uniform color",
        "grid": [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1],
        ],
        "row": 1,
        "col": 1,
        "color": 2,
        "expected": [
            [2, 2, 2],
            [2, 1, 2],
            [2, 2, 2],
        ],
    },
    {
        "name": "Case 4: Large grid",
        "grid": [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
                 [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]],
        "row": 0,
        "col": 0,
        "color": 3,
        "expected": [[3, 3, 3, 3, 3, 3, 3, 3, 3, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 1, 1, 1, 1, 1, 1, 1, 1, 3],
                     [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]],
    },
]

# Parametrize the test cases for single-pass approach
@pytest.mark.parametrize("case", test_cases, ids=lambda case: case["name"])
def test_single_pass_approach(case):
    solution = SinglePassApproach()
    result = solution.colorBorder(
        [row[:] for row in case["grid"]], case["row"], case["col"], case["color"]
    )
    assert result == case["expected"], f"Single Pass Approach: {case['name']} failed."


# Benchmark for pytest-benchmark (optional)
@pytest.mark.parametrize("approach", [SinglePassApproach])
def test_benchmark(benchmark, approach):
    large_grid = [[1] * 100 for _ in range(100)]
    row, col, color = 0, 0, 3

    solution = approach()

    def run():
        solution.colorBorder(large_grid, row, col, color)

    benchmark(run)

