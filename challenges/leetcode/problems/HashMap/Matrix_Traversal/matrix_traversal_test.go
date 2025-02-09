package matrixtraversal

import (
	"reflect"
	"testing"
)

func TestSortDiagonals(t *testing.T) {
	tests := []struct {
		name string
		grid [][]int
		want [][]int
	}{
		{
			name: "Case 1",
			grid: [][]int{
				{1, 7, 3},
				{9, 8, 2},
				{4, 5, 6},
			},
			want: [][]int{
				{8, 2, 3},
				{9, 6, 7},
				{4, 5, 1},
			},
		},
		{
			name: "Case 2",
			grid: [][]int{
				{0, 1},
				{1, 2},
			},
			want: [][]int{
				{2, 1},
				{1, 0},
			},
		},
		{
			name: "Case 3: Single element",
			grid: [][]int{
				{5},
			},
			want: [][]int{
				{5},
			},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := SortDiagonals(tt.grid)
			if !reflect.DeepEqual(got, tt.want) {
				t.Errorf("SortDiagonals() = %v, want %v", got, tt.want)
			}
		})
	}
}

func BenchmarkSortDiagonals(b *testing.B) {
	grid := [][]int{
		{1, 7, 3},
		{9, 8, 2},
		{4, 5, 6},
	}
	for i := 0; i < b.N; i++ {
		_ = SortDiagonals(grid)
	}
}

