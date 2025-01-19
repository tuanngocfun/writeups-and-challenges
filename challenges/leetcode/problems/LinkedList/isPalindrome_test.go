package linkedlist

import (
    "testing"
)

func Test_isPalindrome(t *testing.T) {
    type args struct {
        head []int
    }
    tests := []struct {
        name string
        args args
        want bool
    }{
        {
            name: "Case 1: [1,2,2,1] => true",
            args: args{
                head: []int{1, 2, 2, 1},
            },
            want: true,
        },
        {
            name: "Case 2: [1,2] => false",
            args: args{
                head: []int{1, 2},
            },
            want: false,
        },
        {
            name: "Case 3: [1,2,3,2,1] => true",
            args: args{
                head: []int{1, 2, 3, 2, 1},
            },
            want: true,
        },
        {
            name: "Case 4: [1,2,3,4,5] => false",
            args: args{
                head: []int{1, 2, 3, 4, 5},
            },
            want: false,
        },
        {
            name: "Case 5: [1,1,2,1,1] => true",
            args: args{
                head: []int{1, 1, 2, 1, 1},
            },
            want: true,
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            got := isPalindrome(head)
            if got != tt.want {
                t.Errorf("isPalindrome(%v) = %v, want %v", tt.args.head, got, tt.want)
            }
        })
    }
}

func Benchmark_isPalindrome(b *testing.B) {
    largeInput := make([]int, 0, 1_0000)
    for i := 1; i <= 5000; i++ {
        largeInput = append(largeInput, i)
    }
    for i := 5000; i >= 1; i-- {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput)
        _ = isPalindrome(head)
    }
}

