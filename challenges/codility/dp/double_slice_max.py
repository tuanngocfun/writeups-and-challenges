def solution(A):
    """
    Calculate the maximal sum of any double slice.

    :param A: List of integers
    :return: Maximal sum of any double slice
    """
    N = len(A)
    max_ending_here = [0] * N
    max_starting_here = [0] * N

    # Compute max sum of subarray ending at each position (excluding the position)
    for i in range(1, N - 1):
        max_ending_here[i] = max(0, max_ending_here[i - 1] + A[i])

    # Compute max sum of subarray starting at each position (excluding the position)
    for i in range(N - 2, 0, -1):
        max_starting_here[i] = max(0, max_starting_here[i + 1] + A[i])

    # Calculate the maximum double slice sum
    max_sum = 0
    for i in range(1, N - 1):
        max_sum = max(max_sum, max_ending_here[i - 1] + max_starting_here[i + 1])

    return max_sum

# Test cases for the solution
def test_solution():
    """Run tests for the solution function."""
    import pytest

    @pytest.mark.parametrize("arr, expected", [
        ([3, 2, 6, -1, 4, 5, -1, 2], 17),
        ([5, 6, 7, 8, 9, 10], 31),
        ([-10, -5, -7, -1, -3, -6, -8], 0),
        ([5, -2, 3, 8, -1, 4, -6, 2], 14),
        ([1, 2, 3], 0),
        ([1, -2, 1, 2, 3, -5, 4], 6),
    ])
    def test_cases(arr, expected):
        result = solution(arr)
        assert result == expected, f"For input {arr}, expected {expected} but got {result}"

    pytest.main()

