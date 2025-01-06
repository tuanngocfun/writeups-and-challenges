from typing import List

class Solution:
    def colorBorder(
        self,
        grid: List[List[int]],
        r0: int,
        c0: int,
        color: int
    ) -> List[List[int]]:
        def dfs(i: int, j: int, startColor: int) -> None:
            if i < 0 or i == len(grid) or j < 0 or j == len(grid[0]):  # out of bounds
                return
            if grid[i][j] != startColor:  # not part of the connected component
                return

            grid[i][j] = -startColor  # mark visited with a negative value

            # Explore neighbors
            dfs(i + 1, j, startColor)  # down
            dfs(i - 1, j, startColor)  # up
            dfs(i, j + 1, startColor)  # right
            dfs(i, j - 1, startColor)  # left

            # Check if it's a border cell
            if i == 0 or i == len(grid) - 1 or j == 0 or j == len(grid[0]) - 1:
                return

            if (abs(grid[i + 1][j]) == startColor and
                abs(grid[i - 1][j]) == startColor and
                abs(grid[i][j + 1]) == startColor and
                abs(grid[i][j - 1]) == startColor):
                # If all surrounding cells are the same color, revert to original value
                grid[i][j] = startColor

        # Start DFS from the initial cell
        dfs(r0, c0, grid[r0][c0])

        # Apply the new color to all identified border cells
        for i, row in enumerate(grid):
            for j, num in enumerate(row):
                if num < 0:  # Border cells have negative values
                    grid[i][j] = color

        return grid

