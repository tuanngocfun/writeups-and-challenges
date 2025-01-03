package linkedlist

import (
    "reflect"
    "testing"
)

func Test_swapNodes(t *testing.T) {
    type args struct {
        head []int
        k    int
    }
    tests := []struct {
        name string
        args args
        want []int
    }{
        {
            // Test case matching Example 1
            name: "Case1 [1,2,3,4,5], k=2 => [1,4,3,2,5]",
            args: args{
                head: []int{1, 2, 3, 4, 5},
                k:    2,
            },
            want: []int{1, 4, 3, 2, 5},
        },
        {
            // Test case matching Example 2
            name: "Case2 [7,9,6,6,7,8,3,0,9,5], k=5 => [7,9,6,6,8,7,3,0,9,5]",
            args: args{
                head: []int{7, 9, 6, 6, 7, 8, 3, 0, 9, 5},
                k:    5,
            },
            want: []int{7, 9, 6, 6, 8, 7, 3, 0, 9, 5},
        },
        {
            // Edge case with single element
            name: "Case3 [1], k=1 => [1]",
            args: args{
                head: []int{1},
                k:    1,
            },
            want: []int{1},
        },
        {
            // Edge case with two elements
            name: "Case4 [1,2], k=1 => [2,1]",
            args: args{
                head: []int{1, 2},
                k:    1,
            },
            want: []int{2, 1},
        },
        {
            // Case with no change
            name: "Case5 [1,2,3], k=2 => [1,2,3]",
            args: args{
                head: []int{1, 2, 3},
                k:    2,
            },
            want: []int{1, 2, 3},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            gotHead := swapNodes(head, tt.args.k)
            gotSlice := linkedListToSlice(gotHead)
            if !reflect.DeepEqual(gotSlice, tt.want) {
                t.Errorf("swapNodes(%v, %d) = %v, want %v",
                    tt.args.head, tt.args.k, gotSlice, tt.want)
            }
        })
    }
}

func Benchmark_swapNodes(b *testing.B) {
    // Large input for benchmarking
    largeInput := make([]int, 0, 1_0000)
    for i := 1; i <= 10000; i++ {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput)
        _ = swapNodes(head, 5000) // e.g. swap the middle-ish node
    }
}

