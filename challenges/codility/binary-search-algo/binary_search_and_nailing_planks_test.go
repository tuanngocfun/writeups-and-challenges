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
			C:    []int{2, 3},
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

func Benchmark_Solution(b *testing.B) {
	A := make([]int, 30000)
	B := make([]int, 30000)
	C := make([]int, 30000)

	for i := 0; i < 30000; i++ {
		A[i] = i + 1
		B[i] = i + 2
		C[i] = i + 1
	}

	b.ResetTimer()
	for i := 0; i < b.N; i++ {
		_ = Solution(A, B, C)
	}
}

