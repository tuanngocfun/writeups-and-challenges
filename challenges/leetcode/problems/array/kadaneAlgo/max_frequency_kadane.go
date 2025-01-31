package kadaneAlgo

func MaxFrequency(nums []int, k int) int {
	cnt := make([]int, 51)
	kCount, res := 0, 0

	for _, num := range nums {
		cnt[num] = max(cnt[num], kCount) + 1
		if num == k {
			res++
			kCount++
		}
		res = max(res, cnt[num])
	}

	return res
}

func max(a, b int) int {
	if a > b {
		return a
	}
	return b
}

