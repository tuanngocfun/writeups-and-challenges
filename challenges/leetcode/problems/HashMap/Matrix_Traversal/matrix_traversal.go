package matrixtraversal

import "sort"

// SortDiagonals sorts the diagonals of an n x n matrix based on given conditions
func SortDiagonals(grid [][]int) [][]int {
	n := len(grid)
	diagonals := make(map[int][]int)

	// Step 1: Extract diagonals
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			key := i - j
			diagonals[key] = append(diagonals[key], grid[i][j])
		}
	}

	// Step 2: Sort diagonals
	for key, values := range diagonals {
		if key >= 0 {
			sort.Sort(sort.Reverse(sort.IntSlice(values))) // Non-increasing order
		} else {
			sort.Ints(values) // Non-decreasing order
		}
		diagonals[key] = values
	}

	// Step 3: Replace sorted values in grid
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			grid[i][j] = diagonals[i-j][0]
			diagonals[i-j] = diagonals[i-j][1:]
		}
	}

	return grid
}

