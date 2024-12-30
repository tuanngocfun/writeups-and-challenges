package linkedlist

import (
    "reflect"
    "testing"
)

func Test_SwapNodes(t *testing.T) {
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
            name: "Case 1: [1,2,3,4,5], k=2 => [1,4,3,2,5]",
            args: args{
                head: []int{1, 2, 3, 4, 5},
                k:    2,
            },
            want: []int{1, 4, 3, 2, 5},
        },
        {
            name: "Case 2: [7,9,6,6,7,8,3,0,9,5], k=5 => [7,9,6,6,8,7,3,0,9,5]",
            args: args{
                head: []int{7, 9, 6, 6, 7, 8, 3, 0, 9, 5},
                k:    5,
            },
            want: []int{7, 9, 6, 6, 8, 7, 3, 0, 9, 5},
        },
        {
            name: "Case 3: [1], k=1 => [1]",
            args: args{
                head: []int{1},
                k:    1,
            },
            want: []int{1},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            got := SwapNodes(head, tt.args.k)
            gotSlice := linkedListToSlice(got)
            if !reflect.DeepEqual(gotSlice, tt.want) {
                t.Errorf("SwapNodes(%v, %d) = %v, want %v",
                    tt.args.head, tt.args.k, gotSlice, tt.want)
            }
        })
    }
}
