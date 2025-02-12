package linkedlist

import (
    "reflect"
    "testing"
)

// Test cases for removeElements function
func Test_removeElements(t *testing.T) {
    tests := []struct {
        name string
        head []int
        val  int
        want []int
    }{
        {
            name: "Case 1: Remove 6 from [1,2,6,3,4,5,6]",
            head: []int{1, 2, 6, 3, 4, 5, 6},
            val:  6,
            want: []int{1, 2, 3, 4, 5},
        },
        {
            name: "Case 2: Empty list",
            head: []int{},
            val:  1,
            want: []int{},
        },
        {
            name: "Case 3: Remove all elements",
            head: []int{7, 7, 7, 7},
            val:  7,
            want: []int{},
        },
        {
            name: "Case 4: Remove 3 from [1,3,3,4,5]",
            head: []int{1, 3, 3, 4, 5},
            val:  3,
            want: []int{1, 4, 5},
        },
        {
            name: "Case 5: No elements removed",
            head: []int{1, 2, 3, 4, 5},
            val:  6,
            want: []int{1, 2, 3, 4, 5},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.head) // Use existing function
            gotHead := removeElements(head, tt.val)
            gotSlice := linkedListToSlice(gotHead) // Use existing function
            if !reflect.DeepEqual(gotSlice, tt.want) {
                t.Errorf("removeElements(%v, %v) = %v, want %v",
                    tt.head, tt.val, gotSlice, tt.want)
            }
        })
    }
}

// Benchmark test for performance evaluation
func Benchmark_removeElements(b *testing.B) {
    largeInput := make([]int, 10000)
    for i := range largeInput {
        largeInput[i] = i % 50
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput) // Use existing function
        _ = removeElements(head, 25)
    }
}

