from typing import List

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        if not matrix:
            return 0

        n, m = len(matrix), len(matrix[0])
        dp = [[0] * m for _ in range(n)]
        max_side = 0  # Track the largest square's side length

        for i in range(n):
            for j in range(m):
                if matrix[i][j] == "1":
                    if i == 0 or j == 0:
                        dp[i][j] = 1  # First row and first column directly take the matrix value
                    else:
                        dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1
                    max_side = max(max_side, dp[i][j])  # Update max side length

        return max_side ** 2  # Return the area

