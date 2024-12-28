package linkedlist

import (
    "reflect"
    "testing"
)

func Test_deleteDuplicates(t *testing.T) {
    type args struct {
        head []int
    }
    tests := []struct {
        name string
        args args
        want []int
    }{
        {
            name: "Case 1: [1,2,3,3,4,4,5] => [1,2,5]",
            args: args{
                head: []int{1, 2, 3, 3, 4, 4, 5},
            },
            want: []int{1, 2, 5},
        },
        {
            name: "Case 2: [1,1,1,2,3] => [2,3]",
            args: args{
                head: []int{1, 1, 1, 2, 3},
            },
            want: []int{2, 3},
        },
        {
            name: "Case 3: [1,1] => []",
            args: args{
                head: []int{1, 1},
            },
            want: []int{},
        },
        {
            name: "Case 4: [1,2,3,4,5] => [1,2,3,4,5]",
            args: args{
                head: []int{1, 2, 3, 4, 5},
            },
            want: []int{1, 2, 3, 4, 5},
        },
        {
            name: "Case 5: [1,1,2,3,3] => [2]",
            args: args{
                head: []int{1, 1, 2, 3, 3},
            },
            want: []int{2},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            gotHead := deleteDuplicates(head)
            gotSlice := linkedListToSlice(gotHead)
            if !reflect.DeepEqual(gotSlice, tt.want) {
                t.Errorf("deleteDuplicates(%v) = %v, want %v",
                    tt.args.head, gotSlice, tt.want)
            }
        })
    }
}

func Benchmark_deleteDuplicates(b *testing.B) {
    // Large input for benchmarking
    largeInput := make([]int, 0, 1_0000)
    for i := 1; i <= 10000; i++ {
        largeInput = append(largeInput, i)
    }

    // Duplicate the middle segment
    for i := 5000; i < 5010; i++ {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput)
        _ = deleteDuplicates(head)
    }
}

