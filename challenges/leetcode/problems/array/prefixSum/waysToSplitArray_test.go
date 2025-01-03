package prefixSum

import (
    "testing"
)

func TestWaysToSplitArray(t *testing.T) {
    tests := []struct {
        name string
        nums []int
        want int
    }{
        // Example cases
        {
            name: "Example1 [10,4,-8,7] => 2",
            nums: []int{10, 4, -8, 7},
            want: 2,
        },
        {
            name: "Example2 [2,3,1,0] => 2",
            nums: []int{2, 3, 1, 0},
            want: 2,
        },
        // Edge cases
        {
            name: "Single element [5] => 0",
            nums: []int{5},
            want: 0,
        },
        {
            name: "Two elements [1,2] => 0",
            nums: []int{1, 2},
            want: 0,
        },
        {
            name: "All negative [-1, -2, -3, -4] => 2",
            nums: []int{-1, -2, -3, -4},
            want: 2,
        },
        // Large cases
        {
            name: "All ones [1,1,1,1,1,1,1,1,1,1] => 5",
            nums: []int{1, 1, 1, 1, 1, 1, 1, 1, 1, 1},
            want: 5,
        },
        {
            name: "Mixed [10, -5, 2, 1, -1, 3, 4] => 5",
            nums: []int{10, -5, 2, 1, -1, 3, 4},
            want: 5,
        },
        {
            name: "Alternating signs [1, -1, 1, -1, 1, -1] => 5",
            nums: []int{1, -1, 1, -1, 1, -1},
            want: 5,
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            got := WaysToSplitArray(tt.nums)
            if got != tt.want {
                t.Errorf("WaysToSplitArray(%v) = %d, want %d",
                    tt.nums, got, tt.want)
            }
        })
    }
}

func BenchmarkWaysToSplitArray(b *testing.B) {
    // Benchmark test with a large array
    largeInput := make([]int, 0, 1_00000)
    for i := 1; i <= 100000; i++ {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        _ = WaysToSplitArray(largeInput)
    }
}

