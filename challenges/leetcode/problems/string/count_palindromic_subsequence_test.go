package string

import (
	"testing"
)

func Test_countPalindromicSubsequence(t *testing.T) {
	tests := []struct {
		name string
		s    string
		want int
	}{
		{
			name: "Case 1: aabca => 3",
			s:    "aabca",
			want: 3, // aba, aca, aaa
		},
		{
			name: "Case 2: bbcbaba => 4",
			s:    "bbcbaba",
			want: 4, // bcb, bab, aba, bbb
		},
		{
			name: "Case 3: abc => 0",
			s:    "abc",
			want: 0, // No valid length-3 palindromic subsequences
		},
		{
			name: "Case 4: aaa => 1",
			s:    "aaa",
			want: 1, // Only aaa
		},
		{
			name: "Case 5: abba => 1",
			s:    "abba",
			want: 1, // Only aba
		},
		{
			name: "Case 6: vjuzvviwzxvgmuleyyedvczzfvyzyxzxkywzwwuauyuxfzyxpyxuyyyqeyz => 116",
			s:    "vjuzvviwzxvgmuleyyedvczzfvyzyxzxkywzwwuauyuxfzyxpyxuyyyqeyz",
			want: 116, // Custom large case
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := countPalindromicSubsequence(tt.s); got != tt.want {
				t.Errorf("countPalindromicSubsequence(%v) = %v, want %v", tt.s, got, tt.want)
			}
		})
	}
}

func Benchmark_countPalindromicSubsequence(b *testing.B) {
	largeInput := ""
	for i := 0; i < 10000; i++ {
		largeInput += "abcdefghijklmnopqrstuvwxyz"
	}

	for i := 0; i < b.N; i++ {
		_ = countPalindromicSubsequence(largeInput)
	}
}
