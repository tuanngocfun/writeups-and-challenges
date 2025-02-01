package partitioning

func CountPartitionsEvenSumDifference(nums []int) int {
	totalSum := 0
	for _, num := range nums {
		totalSum += num
	}

	if totalSum%2 != 0 {
		return 0
	}
	return len(nums) - 1
}

