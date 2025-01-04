package dp

import (
	"sort"
)

// maxHeight calculates the maximum stack height for given cuboids
func maxHeight(cuboids [][]int) int {
	// Sort each cuboid's dimensions
	for _, c := range cuboids {
		sort.Ints(c)
	}

	// Sort cuboids by their dimensions (descending order by the largest dimension)
	sort.Slice(cuboids, func(i, j int) bool {
		if cuboids[i][0] != cuboids[j][0] {
			return cuboids[i][0] > cuboids[j][0]
		}
		if cuboids[i][1] != cuboids[j][1] {
			return cuboids[i][1] > cuboids[j][1]
		}
		return cuboids[i][2] > cuboids[j][2]
	})

	// Dynamic programming to calculate the maximum height
	n := len(cuboids)
	dp := make([]int, n)
	res := 0

	for i := 0; i < n; i++ {
		dp[i] = cuboids[i][2] // Base height is the height of the current cuboid
		for j := 0; j < i; j++ {
			// Check if cuboid i can sit on top of cuboid j
			if cuboids[i][0] <= cuboids[j][0] &&
				cuboids[i][1] <= cuboids[j][1] &&
				cuboids[i][2] <= cuboids[j][2] {
				dp[i] = max(dp[i], dp[j]+cuboids[i][2])
			}
		}
		res = max(res, dp[i])
	}

	return res
}

// max returns the maximum of two integers
func max(a, b int) int {
	if a > b {
		return a
	}
	return b
}

