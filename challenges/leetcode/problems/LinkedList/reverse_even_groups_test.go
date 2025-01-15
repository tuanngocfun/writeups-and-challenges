package linkedlist

import (
	"reflect"
	"testing"
)

func Test_reverseEvenLengthGroups(t *testing.T) {
	type args struct {
		head []int
	}
	tests := []struct {
		name string
		args args
		want []int
	}{
		{
			name: "Case 1: [5,2,6,3,9,1,7,3,8,4] => [5,6,2,3,9,1,4,8,3,7]",
			args: args{
				head: []int{5, 2, 6, 3, 9, 1, 7, 3, 8, 4},
			},
			want: []int{5, 6, 2, 3, 9, 1, 4, 8, 3, 7},
		},
		{
			name: "Case 2: [1,1,0,6] => [1,0,1,6]",
			args: args{
				head: []int{1, 1, 0, 6},
			},
			want: []int{1, 0, 1, 6},
		},
		{
			name: "Case 3: [1,1,0,6,5] => [1,0,1,5,6]",
			args: args{
				head: []int{1, 1, 0, 6, 5},
			},
			want: []int{1, 0, 1, 5, 6},
		},
		{
			name: "Case 4: [1,2,3,4] => [1,2,3,4]",
			args: args{
				head: []int{1, 2, 3, 4},
			},
			want: []int{1, 3, 2, 4},
		},
		{
			name: "Case 5: [] => []",
			args: args{
				head: []int{},
			},
			want: []int{},
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			head := buildLinkedList(tt.args.head)
			gotHead := reverseEvenLengthGroups(head)
			gotSlice := linkedListToSlice(gotHead)
			if !reflect.DeepEqual(gotSlice, tt.want) {
				t.Errorf("reverseEvenLengthGroups(%v) = %v, want %v",
					tt.args.head, gotSlice, tt.want)
			}
		})
	}
}

func Benchmark_reverseEvenLengthGroups(b *testing.B) {
	// Large input for benchmarking
	largeInput := make([]int, 0, 1_0000)
	for i := 1; i <= 10000; i++ {
		largeInput = append(largeInput, i)
	}

	for i := 0; i < b.N; i++ {
		head := buildLinkedList(largeInput)
		_ = reverseEvenLengthGroups(head)
	}
}

