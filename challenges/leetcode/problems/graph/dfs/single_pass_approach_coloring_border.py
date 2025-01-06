from typing import List

class Solution:
    def colorBorder(
        self,
        grid: List[List[int]],
        r0: int,
        c0: int,
        color: int
    ) -> List[List[int]]:
        rows, cols = len(grid), len(grid[0])
        startColor = grid[r0][c0]
        visited = set()
        borders = []

        def isBorder(i, j):
            # Check if the cell is on the edge or adjacent to a different color
            if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                return True
            if (grid[i + 1][j] != startColor or
                grid[i - 1][j] != startColor or
                grid[i][j + 1] != startColor or
                grid[i][j - 1] != startColor):
                return True
            return False

        def dfs(i, j):
            if (i < 0 or i >= rows or j < 0 or j >= cols or
                (i, j) in visited or grid[i][j] != startColor):
                return

            visited.add((i, j))

            if isBorder(i, j):
                borders.append((i, j))

            # Explore neighbors
            dfs(i + 1, j)  # down
            dfs(i - 1, j)  # up
            dfs(i, j + 1)  # right
            dfs(i, j - 1)  # left

        # Start DFS from the given cell
        dfs(r0, c0)

        # Apply the new color to border cells
        for i, j in borders:
            grid[i][j] = color

        return grid

