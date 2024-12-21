package linkedlist

import (
	"reflect"
	"testing"
)

// problem 2095
// buildLinkedList builds a singly-linked list from a slice of ints.
func buildLinkedList(nums []int) *ListNode {
	if len(nums) == 0 {
		return nil
	}
	head := &ListNode{Val: nums[0]}
	curr := head
	for _, v := range nums[1:] {
		curr.Next = &ListNode{Val: v}
		curr = curr.Next
	}
	return head
}

// linkedListToSlice transforms a linked list back into a slice of ints.
func linkedListToSlice(head *ListNode) []int {
    if head == nil {
        return []int{}
    }
    var vals []int
    for head != nil {
        vals = append(vals, head.Val)
        head = head.Next
    }
    return vals
}


func Test_deleteMiddle(t *testing.T) {
	type args struct {
		head []int
	}
	tests := []struct {
		name string
		args args
		want []int
	}{
		{
			name: "Example1 [1,3,4,7,1,2,6]",
			args: args{head: []int{1, 3, 4, 7, 1, 2, 6}},
			want: []int{1, 3, 4, 1, 2, 6},
		},
		{
			name: "Example2 [1,2,3,4]",
			args: args{head: []int{1, 2, 3, 4}},
			want: []int{1, 2, 4},
		},
		{
			name: "Example3 [2,1]",
			args: args{head: []int{2, 1}},
			want: []int{2},
		},
		{
			name: "SingleNode [1]",
			args: args{head: []int{1}},
			want: []int{},
		},
		{
			name: "FiveNodes [1,2,3,4,5]",
			args: args{head: []int{1, 2, 3, 4, 5}},
			want: []int{1, 2, 4, 5}, // middle index = floor(5/2) = 2 => remove value 3
		},
		{
			name: "SixNodes [1,2,3,4,5,6]",
			args: args{head: []int{1, 2, 3, 4, 5, 6}},
			want: []int{1, 2, 3, 5, 6}, // middle index = floor(6/2) = 3 => remove value 4
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			head := buildLinkedList(tt.args.head)
			gotHead := deleteMiddle(head)
			gotSlice := linkedListToSlice(gotHead)
			if !reflect.DeepEqual(gotSlice, tt.want) {
				t.Errorf("deleteMiddle(%v) = %v, want %v",
					tt.args.head, gotSlice, tt.want)
			}
		})
	}
}

func Benchmark_deleteMiddle(b *testing.B) {
	// Large input for benchmarking
	largeInput := make([]int, 0, 1_0000)
	for i := 1; i <= 10000; i++ {
		largeInput = append(largeInput, i)
	}

	for i := 0; i < b.N; i++ {
		head := buildLinkedList(largeInput)
		_ = deleteMiddle(head)
	}
}
