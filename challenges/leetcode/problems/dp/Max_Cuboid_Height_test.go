package dp

import (
	"testing"
)

func Test_maxHeight(t *testing.T) {
	tests := []struct {
		name     string
		cuboids  [][]int
		expected int
	}{
		{
			name: "Case 1: Simple case",
			cuboids: [][]int{
				{50, 45, 20},
				{95, 37, 53},
				{45, 23, 12},
			},
			expected: 190,
		},
		{
			name: "Case 2: Two cuboids",
			cuboids: [][]int{
				{38, 25, 45},
				{76, 35, 3},
			},
			expected: 76,
		},
		{
			name: "Case 3: Multiple similar cuboids",
			cuboids: [][]int{
				{7, 11, 17},
				{7, 17, 11},
				{11, 7, 17},
				{11, 17, 7},
				{17, 7, 11},
				{17, 11, 7},
			},
			expected: 102,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			result := maxHeight(tt.cuboids)
			if result != tt.expected {
				t.Errorf("maxHeight(%v) = %v, expected %v", tt.cuboids, result, tt.expected)
			}
		})
	}
}

func Benchmark_maxHeight(b *testing.B) {
	cuboids := [][]int{
		{7, 11, 17},
		{7, 17, 11},
		{11, 7, 17},
		{11, 17, 7},
		{17, 7, 11},
		{17, 11, 7},
	}

	for i := 0; i < b.N; i++ {
		_ = maxHeight(cuboids)
	}
}

