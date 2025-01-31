package kadaneAlgo

import (
	"testing"
	"reflect"
)

func TestMaxFrequency(t *testing.T) {
	tests := []struct {
		name string
		nums []int
		k    int
		want int
	}{
		{
			name: "Case 1",
			nums: []int{1, 2, 3, 4, 5, 6},
			k:    1,
			want: 2,
		},
		{
			name: "Case 2",
			nums: []int{10, 2, 3, 4, 5, 5, 4, 3, 2, 2},
			k:    10,
			want: 4,
		},
		{
			name: "Case 3",
			nums: []int{2, 3, 7, 1, 7},
			k:    7,
			want: 3,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := MaxFrequency(tt.nums, tt.k); !reflect.DeepEqual(got, tt.want) {
				t.Errorf("MaxFrequency() = %v, want %v", got, tt.want)
			}
		})
	}
}

func BenchmarkMaxFrequency(b *testing.B) {
	nums := []int{1, 16, 35, 3, 32, 1, 10, 34, 2, 47, 2, 50, 23, 23, 22, 27, 18, 43, 35, 30, 27, 40, 17, 39, 1, 34, 28, 17, 43, 2, 15, 31, 46, 34, 35, 15, 7, 33, 26, 44, 45, 20, 35, 40, 22, 6, 41, 45, 20, 25, 33, 12, 15, 18, 6, 48, 2, 45, 26, 15, 15, 37, 26, 24, 32, 41, 14, 35, 20, 40, 5, 45, 24, 10, 20, 6, 18, 4, 18, 7, 24, 32, 27, 6, 27, 5, 28, 38, 38, 26, 25, 35, 2, 32, 31, 36, 26, 19, 5, 5, 18, 37, 23, 47, 47, 39, 49, 36, 41, 43, 9, 50}
	k := 19

	for i := 0; i < b.N; i++ {
		_ = MaxFrequency(nums, k)
	}
}

