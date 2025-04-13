import pytest
from minimum_operations import Solution

@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([3, 9, 7], 5, 4),     # Case 1
        ([4, 1, 3], 4, 0),     # Case 2
        ([3, 2], 6, 5),        # Case 3
        ([1, 2, 3], 3, 0),     # Custom: already divisible
        ([1, 1, 1, 1], 2, 0),  # Custom: sum = 4, divisible by 2
    ],
)
def test_min_operations(solution, nums, k, expected):
    result = solution.minOperations(nums, k)
    assert result == expected, f"Failed for nums={nums}, k={k}"

