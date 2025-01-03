package prefixSum

func WaysToSplitArray(nums []int) int {
    totalSum := 0
    for _, val := range nums {
        totalSum += val
    }

    prefixSum := 0
    validSplits:= 0

    for i := 0; i < len(nums)-1; i++ {
        prefixSum += nums[i]// Add the current element
        rightSum := totalSum - prefixSum //sum of the right part
        if prefixSum >= rightSum {
            validSplits++
        }
    }

    return validSplits
}
