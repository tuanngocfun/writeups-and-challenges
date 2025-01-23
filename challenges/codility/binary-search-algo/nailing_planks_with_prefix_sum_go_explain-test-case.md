# Problem Explanation: Nailing Planks

The **Nailing Planks** problem involves the following scenario:

- You have **planks** defined by their start and end positions. Each plank is represented by two arrays:
  - `A[i]`: the start position of the `i`-th plank.
  - `B[i]`: the end position of the `i`-th plank.

- You also have **nails** that can be hammered at specific positions, represented by the array `C`. Each nail can nail all planks whose intervals contain the nail's position.

- **Goal:** Find the **minimum number of nails** required to nail all planks. If it's not possible to nail all planks, return `-1`.

### Example:
- Planks: `A = [1, 4], B = [4, 5]`
- Nails: `C = [2, 6]`

Plank 1 (\([1..4]\)) is nailed by nail at position `2`. 
Plank 2 (\([4..5]\)) is nailed by nail `6`. 

Result: All planks are nailed, and the answer is `2` (the two nails used).

---

# Algorithm Explanation
To solve this efficiently:

1. **Binary Search for Minimum Nails**
   - Use binary search to find the minimum number of nails needed. Start with all nails (`1..len(C)`) and narrow down based on whether using a given number of nails can nail all planks.

2. **Prefix Sum for Nail Coverage**
   - Construct a prefix sum array to quickly check if nails exist within a range.
   - For a plank \([A[i], B[i]]\), if `prefix[B[i]] - prefix[A[i]-1] > 0`, it is nailed.

3. **Function to Check Plank Coverage**
   - Iterate over all planks, using the prefix sum array, and confirm whether each plank is covered by the nails considered so far.

---

# Code Implementation
```go
package binary_search_algo

import "fmt" // For debugging purposes

// Solution determines the minimum number of nails required to nail all planks.
func Solution(A []int, B []int, C []int) int {
	M := len(C)

	// Find the maximum position for prefix sums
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
			right = mid - 1
		} else {
			left = mid + 1
		}
	}

	return result
}

// Helper function to check if all planks can be nailed
func canNailAllPlanks(A []int, B []int, C []int, nailCount int, maxPos int) bool {
	// Create prefix sum array for nails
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
		if prefix[end]-(func() int {
			if start > 1 {
				return prefix[start-1]
			}
			return 0
		}()) == 0 {
			return false
		}
	}

	return true
}
```

---

# Test Cases

## Markdown Script
```go
package binary_search_algo

import (
	"testing"
)

func Test_Solution(t *testing.T) {
	tests := []struct {
		name string
		A    []int
		B    []int
		C    []int
		want int
	}{
		{
			name: "Case 1: Example from the problem",
			A:    []int{1, 4, 5, 8},
			B:    []int{4, 5, 9, 10},
			C:    []int{4, 6, 7, 10, 2},
			want: 4,
		},
		{
			name: "Case 2: Single plank nailed by one nail",
			A:    []int{1},
			B:    []int{2},
			C:    []int{2},
			want: 1,
		},
		{
			name: "Case 3: Multiple planks nailed by one nail",
			A:    []int{1, 2, 3},
			B:    []int{3, 4, 5},
			C:    []int{3},
			want: 1,
		},
		{
			name: "Case 4: Impossible to nail all planks",
			A:    []int{1, 5},
			B:    []int{4, 8},
			C:    []int{2, 3}, // Nails cannot reach the second plank
			want: -1,
		},
		{
			name: "Case 5: All nails are required",
			A:    []int{1, 3, 7},
			B:    []int{2, 5, 8},
			C:    []int{1, 3, 7},
			want: 3,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := Solution(tt.A, tt.B, tt.C); got != tt.want {
				t.Errorf("Solution(%v, %v, %v) = %v, want %v", tt.A, tt.B, tt.C, got, tt.want)
			}
		})
	}
}
```

---

# Explanation of Test Cases

### **Case 1: Example from the problem**
- **Input:**
  - Planks: `A = [1, 4, 5, 8], B = [4, 5, 9, 10]`
  - Nails: `C = [4, 6, 7, 10, 2]`
- **Logic:**
  - Plank 1 (\([1..4]\)) is nailed by nail `4`.
  - Plank 2 (\([4..5]\)) is nailed by nail `6`.
  - Plank 3 (\([5..9]\)) is nailed by nail `7`.
  - Plank 4 (\([8..10]\)) is nailed by nail `10`.
  - The solution is `4` because the first four nails in the sequence are sufficient to nail all planks.

### **Case 2: Single plank nailed by one nail**
- **Input:**
  - Planks: `A = [1], B = [2]`
  - Nails: `C = [2]`
- **Logic:**
  - Plank 1 (\([1..2]\)) is nailed by nail `2`.
  - The solution is `1` because only one nail is required.

### **Case 3: Multiple planks nailed by one nail**
- **Input:**
  - Planks: `A = [1, 2, 3], B = [3, 4, 5]`
  - Nails: `C = [3]`
- **Logic:**
  - Nail `3` nails all three planks because it lies within their respective ranges:
    - Plank 1 (\([1..3]\)), Plank 2 (\([2..4]\)), and Plank 3 (\([3..5]\)).
  - The solution is `1` because one nail is sufficient to nail all planks.

### **Case 4: Impossible to nail all planks**
- **Input:**
  - Planks: `A = [1, 5], B = [4, 8]`
  - Nails: `C = [2, 3]`
- **Logic:**
  - Nail `2` nails Plank 1 (\([1..4]\)), but no nail exists to nail Plank 2 (\([5..8]\)).
  - The solution is `-1` because it is impossible to nail all planks.

### **Case 5: All nails are required**
- **Input:**
  - Planks: `A = [1, 3, 7], B = [2, 5, 8]`
  - Nails: `C = [1, 3, 7]`
- **Logic:**
  - Nail `1` nails Plank 1 (\([1..2]\)).
  - Nail `3` nails Plank 2 (\([3..5]\)).
  - Nail `7` nails Plank 3 (\([7..8]\)).
  - The solution is `3` because all three nails are required to nail all planks.

---

# Explanation of the Algorithm

The algorithm uses **binary search** to minimize the number of nails, combined with a **prefix sum** to efficiently check whether all planks are nailed. Here’s how it works:

1. **Binary Search**: The algorithm searches for the smallest number of nails that can nail all planks, starting with all nails and progressively narrowing down.

2. **Prefix Sum**: To efficiently check whether a plank is nailed, a prefix sum array is built to store the cumulative count of nails at every position. Using this array, we can determine in constant time whether a nail exists within a plank’s range.

3. **Nailing Check**: For each plank, the algorithm checks if there’s at least one nail within the plank’s range using the prefix sum.

---

# Edge Case: Impossible Scenario

### Example:
Planks: `[1, 5]`, `[6, 8]` 
Nails: `[2, 3]` 
- Plank 1 is nailed by nails at positions `2` and `3`.
- Plank 2 cannot be nailed because there are no nails in the range `[6, 8]`.
- **Result:** `-1` (impossible to nail all planks).

---

# References for Additional Solutions

For more explanations and solutions, you can check out these resources:

1. **Codility Official Lesson**: [Nailing Planks Problem on Codility](https://app.codility.com/programmers/lessons/14-binary_search_algorithm/nailing_planks/)
2. **Martin Kysel's Blog**: [Detailed Explanation and Solution](https://martinkysel.com/codility-nailingplanks-solution/)
3. **Code Says Blog**: [Solution Breakdown](https://codesays.com/2014/solution-to-nailing-planks-by-codility/)
4. **YouTube Video**: [Visual Walkthrough of the Solution](https://www.youtube.com/watch?v=WO8Ww4fxYpk)

