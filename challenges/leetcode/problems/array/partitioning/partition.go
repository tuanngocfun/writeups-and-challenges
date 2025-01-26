package partitioning

func CountPartitionsEvenSumDifference(nums []int) int {
	// Calculate the total sum of the array
	totalSum := 0
	for _, num := range nums {
		totalSum += num
	}

	// Check if the total sum is even or odd
	if totalSum%2 == 0 {
		return len(nums) - 1
	} else {
		return 0
	}
}

