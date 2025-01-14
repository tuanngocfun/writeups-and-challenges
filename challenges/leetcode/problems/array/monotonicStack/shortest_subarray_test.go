package monotonicStack

import (
	"testing"
)

func TestFindLengthOfShortestSubarray(t *testing.T) {
	t.Run("Example 1", func(t *testing.T) {
		arr := []int{1, 2, 3, 10, 4, 2, 3, 5}
		got := FindLengthOfShortestSubarray(arr)
		want := 3
		if got != want {
			t.Errorf("FindLengthOfShortestSubarray(%v) = %d; want %d", arr, got, want)
		}
	})

	t.Run("Example 2", func(t *testing.T) {
		arr := []int{5, 4, 3, 2, 1}
		got := FindLengthOfShortestSubarray(arr)
		want := 4
		if got != want {
			t.Errorf("FindLengthOfShortestSubarray(%v) = %d; want %d", arr, got, want)
		}
	})

	t.Run("Example 3", func(t *testing.T) {
		arr := []int{1, 2, 3}
		got := FindLengthOfShortestSubarray(arr)
		want := 0
		if got != want {
			t.Errorf("FindLengthOfShortestSubarray(%v) = %d; want %d", arr, got, want)
		}
	})

	t.Run("Edge case: Single element", func(t *testing.T) {
		arr := []int{1}
		got := FindLengthOfShortestSubarray(arr)
		want := 0
		if got != want {
			t.Errorf("FindLengthOfShortestSubarray(%v) = %d; want %d", arr, got, want)
		}
	})

	t.Run("Edge case: Already sorted array", func(t *testing.T) {
		arr := []int{1, 2, 3, 4, 5}
		got := FindLengthOfShortestSubarray(arr)
		want := 0
		if got != want {
			t.Errorf("FindLengthOfShortestSubarray(%v) = %d; want %d", arr, got, want)
		}
	})
}

func BenchmarkFindLengthOfShortestSubarray(b *testing.B) {
	for i := 0; i < b.N; i++ {
		arr := []int{1, 2, 3, 10, 4, 2, 3, 5}
		FindLengthOfShortestSubarray(arr)
	}
}

