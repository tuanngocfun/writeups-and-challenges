package linkedlist

import (
    "testing"
)

func Test_pairSum(t *testing.T) {
    type args struct {
        head []int
    }
    tests := []struct {
        name string
        args args
        want int
    }{
        {
            name: "Case 1: Even Length List",
            args: args{head: []int{1, 2, 3, 4, 5, 6}},
            want: 7, // Pairs: (1+6, 2+5, 3+4) => max(7,7,7)
        },
        {
            name: "Case 2: Another Even Length List",
            args: args{head: []int{4, 2, 2, 3}},
            want: 7, // Pairs: (4+3, 2+2) => max(7,4)
        },
        {
            name: "Case 3: Simple Twin Pair",
            args: args{head: []int{1, 100}},
            want: 101, // Only one pair: (1+100)
        },
        {
            name: "Case 4: Identical Values",
            args: args{head: []int{5, 5, 5, 5}},
            want: 10, // Pairs: (5+5, 5+5) => max(10,10)
        },
        {
            name: "Case 5: Large Numbers",
            args: args{head: []int{10, 20, 30, 40, 50, 60}},
            want: 70, // Pairs: (10+60, 20+50, 30+40) => max(70,70,70)
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            got := pairSum(head)
            if got != tt.want {
                t.Errorf("pairSum(%v) = %v, want %v", tt.args.head, got, tt.want)
            }
        })
    }
}

func Benchmark_pairSum(b *testing.B) {
    largeList := make([]int, 5000)
    for i := 0; i < 5000; i++ {
        largeList[i] = i % 100 // Repeating numbers for benchmarking
    }

    head := buildLinkedList(largeList)
    for i := 0; i < b.N; i++ {
        _ = pairSum(head)
    }
}

