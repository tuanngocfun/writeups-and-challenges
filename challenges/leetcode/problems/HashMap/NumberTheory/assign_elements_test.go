package NumberTheory

import (
    "reflect"
    "testing"
)

func Test_assignElements(t *testing.T) {
    tests := []struct {
        name     string
        groups   []int
        elements []int
        want     []int
    }{
        {
            name:     "Case 1",
            groups:   []int{8, 4, 3, 2, 4},
            elements: []int{4, 2},
            want:     []int{0, 0, -1, 1, 0},
        },
        {
            name:     "Case 2",
            groups:   []int{2, 3, 5, 7},
            elements: []int{5, 3, 3},
            want:     []int{-1, 1, 0, -1},
        },
        {
            name:     "Case 3",
            groups:   []int{10, 21, 30, 41},
            elements: []int{2, 1},
            want:     []int{0, 1, 0, 1},
        },
        {
            name:     "Case 4 (No valid assignments)",
            groups:   []int{11, 13, 17},
            elements: []int{2, 4, 6},
            want:     []int{-1, -1, -1},
        },
        {
            name:     "Case 5 (All elements are 1)",
            groups:   []int{7, 8, 9, 10},
            elements: []int{1},
            want:     []int{0, 0, 0, 0},
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            got := assignElements(tt.groups, tt.elements)
            if !reflect.DeepEqual(got, tt.want) {
                t.Errorf("assignElements(%v, %v) = %v, want %v",
                    tt.groups, tt.elements, got, tt.want)
            }
        })
    }
}

func Benchmark_assignElements(b *testing.B) {
    largeGroups := make([]int, 10000)
    largeElements := make([]int, 1000)

    // Generate test case with numbers up to 100000
    for i := 0; i < 10000; i++ {
        largeGroups[i] = (i + 1) * 10
    }
    for i := 0; i < 1000; i++ {
        largeElements[i] = (i + 1) * 3
    }

    for i := 0; i < b.N; i++ {
        _ = assignElements(largeGroups, largeElements)
    }
}

