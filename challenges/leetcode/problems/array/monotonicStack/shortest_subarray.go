package monotonicStack

// FindLengthOfShortestSubarray finds the shortest subarray that can be removed to make the array sorted.
func FindLengthOfShortestSubarray(arr []int) int {
	n := len(arr)

	// Step 1: Find the longest non-decreasing prefix
	left := 0
	for left+1 < n && arr[left] <= arr[left+1] {
		left++
	}

	// If the entire array is already sorted
	if left == n-1 {
		return 0
	}

	// Step 2: Find the longest non-decreasing suffix
	right := n - 1
	for right > 0 && arr[right-1] <= arr[right] {
		right--
	}

	// Step 3: Initialize minimum removal
	minRemove := min(n-left-1, right)

	// Step 4: Merge prefix and suffix using two pointers
	i, j := 0, right
	for i <= left && j < n {
		if arr[i] <= arr[j] {
			minRemove = min(minRemove, j-i-1)
			i++
		} else {
			j++
		}
	}

	return minRemove
}

// Helper function to calculate the minimum of two integers
func min(a, b int) int {
	if a < b {
		return a
	}
	return b
}

