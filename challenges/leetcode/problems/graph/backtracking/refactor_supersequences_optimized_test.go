package supersequences

import (
	"reflect"
	"testing"
)

// equalSolutionSet compares two slices of frequency vectors ([][]int) as unordered sets.
func equalSolutionSet1(a, b [][]int) bool {
	if len(a) != len(b) {
		return false
	}
	used := make([]bool, len(b))
	for _, rowA := range a {
		match := -1
		for j, rowB := range b {
			if !used[j] && reflect.DeepEqual(rowA, rowB) {
				match = j
				break
			}
		}
		if match == -1 {
			return false
		}
		used[match] = true
	}
	return true
}

// TestSupersequences runs the table-driven test cases that mirror the Python tests.
func TestRefactorSupersequences(t *testing.T) {
	testCases := []struct {
		name     string
		words    []string
		expected [][]int
	}{
		{
			name:  "Basic test: ab, ba",
			words: []string{"ab", "ba"},
			expected: [][]int{
				{1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
				{2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Basic test: aa, ac",
			words: []string{"aa", "ac"},
			expected: [][]int{
				{2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Basic test: aa, bb, cc",
			words: []string{"aa", "bb", "cc"},
			expected: [][]int{
				{2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Cyclic dependencies: pr, rq, qp",
			words: []string{"pr", "rq", "qp"},
			expected: [][]int{
				{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0},
				{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0},
				{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Complex letter groups: jq, iq, qj, qi, ij",
			words: []string{"jq", "iq", "qj", "qi", "ij"},
			expected: [][]int{
				{0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Another complex group: ie, zi, ez, oz, ce, eo, zo",
			words: []string{"ie", "zi", "ez", "oz", "ce", "eo", "zo"},
			expected: [][]int{
				{0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2},
			},
		},
		{
			name:  "Larger sets #1: cj, jc, ni, kj, jn, pa, li, nc",
			words: []string{"cj", "jc", "ni", "kj", "jn", "pa", "li", "nc"},
			expected: [][]int{
				{1, 0, 1, 0, 0, 0, 0, 0, 1, 2, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
				{1, 0, 2, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0},
			},
		},
		{
			name:  "Larger sets #2: mg, mm, dq, ma, ez, ug, gm, go, ...",
			words: []string{"mg", "mm", "dq", "ma", "ez", "ug", "gm", "go", "qm", "od", "eu", "dz", "ga", "du"},
			expected: [][]int{
				{1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 1, 0, 1, 0, 0, 0, 2, 0, 0, 0, 0, 1},
				{1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 2, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1},
				{1, 0, 0, 1, 1, 0, 2, 0, 0, 0, 0, 0, 2, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1},
				{1, 0, 0, 2, 1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1},
			},
		},
		{
			name: "Stress test: many word pairs",
			words: []string{
				"iw", "ks", "bi", "jd", "xe", "ky", "yh", "ys", "wk", "xw", "kd", "wi", "se", "hx", "yi", "wy",
				"wd", "bc", "er", "sc", "xk", "xj", "kr", "bh", "ij", "eb", "kh", "kw", "ji", "is", "hk", "hs",
				"bd", "jb", "yr", "ew", "bj", "xd", "dk", "sb", "si", "bx", "di", "yw", "dx", "rs", "ie", "cr",
				"wx", "rd", "rb", "br", "ek", "cs", "kx", "rc", "dr", "yx", "ws", "xs", "dc", "cb", "wc", "hd",
				"ke", "ix", "hc", "dj", "sy", "je", "ch", "ir", "sx", "de", "rj", "ec", "rk", "xh", "by", "hj",
				"ki", "xc",
			},
			expected: [][]int{
				{0, 1, 2, 1, 2, 0, 0, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 1, 0},
				{0, 2, 1, 1, 1, 0, 0, 2, 1, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 1, 0},
				{0, 2, 1, 2, 1, 0, 0, 2, 1, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 1, 1, 0},
				{0, 2, 1, 2, 1, 0, 0, 2, 2, 1, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 1, 1, 0},
				{0, 2, 2, 1, 1, 0, 0, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 2, 2, 1, 0},
				{0, 2, 2, 2, 1, 0, 0, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 2, 2, 1, 0},
				{0, 2, 2, 2, 1, 0, 0, 2, 1, 2, 2, 0, 0, 0, 0, 0, 0, 1, 2, 0, 0, 0, 2, 1, 1, 0},
				{0, 2, 2, 2, 2, 0, 0, 1, 2, 1, 2, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 2, 2, 0},
			},
		},
	}

	for _, tc := range testCases {
		t.Run(tc.name, func(t *testing.T) {
			got := refactorSupersequences(tc.words)
			if !equalSolutionSet(got, tc.expected) {
				t.Errorf("FAILED: %s\nWords = %v\nExpected = %v\nGot = %v",
					tc.name, tc.words, tc.expected, got)
			}
		})
	}
}
