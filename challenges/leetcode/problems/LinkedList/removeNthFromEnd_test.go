package linkedlist

import (
    "reflect"
    "testing"
)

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

func Test_removeNthFromEnd(t *testing.T) {
    type args struct {
        head []int
        n    int
    }
    tests := []struct {
        name string
        args args
        want []int
    }{
        {
            // Matches your screenshot #1: remove the 2nd from the end of [1,2,3,4,5]
            name: "Case1 [1,2,3,4,5], n=2 => [1,2,3,5]",
            args: args{
                head: []int{1, 2, 3, 4, 5},
                n:    2,
            },
            want: []int{1, 2, 3, 5},
        },
        {
            // Matches your screenshot #2: remove last node from [1]
            name: "Case2 [1], n=1 => []",
            args: args{
                head: []int{1},
                n:    1,
            },
            want: []int{},
        },
        {
            // Matches your screenshot #3: remove last node from [1,2]
            name: "Case3 [1,2], n=1 => [1]",
            args: args{
                head: []int{1, 2},
                n:    1,
            },
            want: []int{1},
        },
        {
            // Extra example
            name: "ThreeNodes [1,2,3], n=1 => [1,2]",
            args: args{
                head: []int{1, 2, 3},
                n:    1,
            },
            want: []int{1, 2},
        },
        {
            // Extra example
            name: "FourNodes [1,2,3,4], n=2 => [1,2,4]",
            args: args{
                head: []int{1, 2, 3, 4},
                n:    2,
            },
            want: []int{1, 2, 4},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            gotHead := removeNthFromEnd(head, tt.args.n)
            gotSlice := linkedListToSlice(gotHead)
            if !reflect.DeepEqual(gotSlice, tt.want) {
                t.Errorf("removeNthFromEnd(%v, %d) = %v, want %v",
                    tt.args.head, tt.args.n, gotSlice, tt.want)
            }
        })
    }
}

func Benchmark_removeNthFromEnd(b *testing.B) {
    // Large input for benchmarking
    largeInput := make([]int, 0, 1_0000)
    for i := 1; i <= 10000; i++ {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput)
        _ = removeNthFromEnd(head, 5000) // e.g. remove the middle-ish node
    }
}

