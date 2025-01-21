import pytest
from double_slice_max import solution

@pytest.mark.parametrize("arr, expected", [
    ([3, 2, 6, -1, 4, 5, -1, 2], 17),
    ([5, 6, 7, 8, 9, 10], 24),
    ([-10, -5, -7, -1, -3, -6, -8], 0),
    ([5, -2, 3, 8, -1, 4, -6, 2], 15),
    ([1, 2, 3], 0),
    ([1, -2, 1, 2, 3, -5, 4], 6),
])
def test_solution(arr, expected):
    result = solution(arr)
    assert result == expected, f"For input {arr}, expected {expected} but got {result}"

if __name__ == "__main__":
    pytest.main()

