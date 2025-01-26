package partitioning

import (
	"testing"
)

func TestCountPartitionsEvenSumDifference(t *testing.T) {
	tests := []struct {
		name string
		nums []int
		want int
	}{
		{
			name: "Case 1: [10,10,3,7,6] => 4",
			nums: []int{10, 10, 3, 7, 6},
			want: 4,
		},
		{
			name: "Case 2: [1,2,2] => 0",
			nums: []int{1, 2, 2},
			want: 0,
		},
		{
			name: "Case 3: [2,4,6,8] => 3",
			nums: []int{2, 4, 6, 8},
			want: 3,
		},
		{
			name: "Case 4: [1,3,5,7] => 0",
			nums: []int{1, 3, 5, 7},
			want: 3,
		},
		{
			name: "Case 5: [0,0,0,0] => 3",
			nums: []int{0, 0, 0, 0},
			want: 3,
		},
		{
			name: "Case 6: [100,100,100] => 2",
			nums: []int{100, 100, 100},
			want: 2,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := CountPartitionsEvenSumDifference(tt.nums); got != tt.want {
				t.Errorf("CountPartitionsEvenSumDifference(%v) = %v, want %v", tt.nums, got, tt.want)
			}
		})
	}
}

func BenchmarkCountPartitionsEvenSumDifference(b *testing.B) {
	largeInput := make([]int, 1000)
	for i := range largeInput {
		largeInput[i] = 100 // Filling with large constant numbers
	}

	for i := 0; i < b.N; i++ {
		_ = CountPartitionsEvenSumDifference(largeInput)
	}
}

