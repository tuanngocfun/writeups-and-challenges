package binary_search_algo

// Solution determines the minimum number of nails required to nail all planks.
//
// Parameters:
// - A: Array representing the start positions of planks.
// - B: Array representing the end positions of planks.
// - C: Array representing the positions where nails can be hammered.
//
// Returns:
// - The minimum number of nails needed to nail all planks. If it's not possible, returns -1.
func Solution(A []int, B []int, C []int) int {
	// Length of array A is not explicitly used, so this assignment is unnecessary.
	M := len(C)

	// Find the maximum possible position
	maxPos := 0
	for _, val := range B {
		if val > maxPos {
			maxPos = val
		}
	}
	for _, val := range C {
		if val > maxPos {
			maxPos = val
		}
	}

	left, right := 1, M
	result := -1

	// Binary search to find the minimum number of nails
	for left <= right {
		mid := (left + right) / 2
		if canNailAllPlanks(A, B, C, mid, maxPos) {
			result = mid
			right = mid - 1 // Try fewer nails
		} else {
			left = mid + 1 // Increase nails
		}
	}

	return result
}

// canNailAllPlanks checks if all planks can be nailed using the first `nailCount` nails.
//
// Parameters:
// - A: Array representing the start positions of planks.
// - B: Array representing the end positions of planks.
// - C: Array representing the positions where nails can be hammered.
// - nailCount: Number of nails to consider from the C array.
// - maxPos: The maximum position in the prefix sum array.
//
// Returns:
// - true if all planks can be nailed using the given nails, false otherwise.
func canNailAllPlanks(A []int, B []int, C []int, nailCount int, maxPos int) bool {
	// Create prefix sum array to mark nail positions
	prefix := make([]int, maxPos+1)
	for i := 0; i < nailCount; i++ {
		prefix[C[i]]++
	}

	// Compute prefix sums
	for i := 1; i <= maxPos; i++ {
		prefix[i] += prefix[i-1]
	}

	// Check if all planks are nailed
	for i := 0; i < len(A); i++ {
		start := A[i]
		end := B[i]
		nailed := prefix[end] - (func() int {
			if start > 1 {
				return prefix[start-1]
			}
			return 0
		}())

		// Debugging output
		//fmt.Printf("Plank %d: [%d, %d], Nails: %d\n", i, start, end, nailed)

		if nailed == 0 {
			return false
		}
	}

	return true
}

