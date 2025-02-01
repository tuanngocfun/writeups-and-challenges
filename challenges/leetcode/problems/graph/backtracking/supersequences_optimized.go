package supersequences

import (
	"math"
	"math/bits"
)

// supersequences computes all minimal frequency assignments as a slice of 26-length vectors.
// Each vector represents the frequency (either 1 or 2) of each letter from 'a' to 'z'.
// Letters not present in the input words remain 0.
func supersequences(words []string) [][]int {
	// ----------------------------
	// Step 1: Collect Letters and Build the Graph
	// ----------------------------
	// all: a bitmask representing all letters present in any word.
	// For example, if letters 'a', 'b' and 'c' are present, then bit positions 0, 1, 2 are set.
	all := 0

	// g: an array of 26 slices, one for each letter.
	// For a given letter x (0-indexed for 'a' to 'z'), g[x] holds all letters y such that there is an edge x->y.
	var g [26][]int

	// Process each word (assumed to be of length 2).
	for _, s := range words {
		// Map the characters 'a'-'z' to numbers 0-25.
		x, y := int(s[0]-'a'), int(s[1]-'a')
		// Set the bits for both letters x and y in the bitmask 'all'.
		all |= 1<<x | 1<<y
		// Add an edge from letter x to letter y.
		g[x] = append(g[x], y)
	}

	// ----------------------------
	// Step 2: Define Cycle Detection for a Given Submask
	// ----------------------------
	// The purpose of hasCycle is to determine if the graph (when ignoring some letters)
	// contains a cycle. The parameter 'sub' is a bitmask representing a subset of letters
	// that we want to “ignore” (or consider as already having frequency 2).
	// In other words, we only check for cycles among letters *not* in 'sub'.
	hasCycle := func(sub int) bool {
		// color is an array to mark the DFS state of each letter:
		// 0 = unvisited, 1 = visiting (in recursion stack), 2 = finished.
		var color [26]int8

		// Define a DFS function to detect a cycle starting from letter x.
		var dfs func(x int) bool
		dfs = func(x int) bool {
			// Mark the current node as being visited.
			color[x] = 1
			// Iterate over all neighbors y of x.
			for _, y := range g[x] {
				// The comment "只遍历不在 sub 中的字母" means "only traverse letters that are not in sub".
				// If letter y is in the subset (i.e. we are ignoring it), skip it.
				if (sub>>y)&1 > 0 {
					continue
				}
				// If y is already in the current recursion stack (color==1), a cycle is found.
				// Or if y is unvisited (color==0) and dfs(y) returns true, then a cycle is detected.
				if color[y] == 1 || (color[y] == 0 && dfs(y)) {
					return true
				}
			}
			// Mark x as finished.
			color[x] = 2
			return false
		}

		// Run DFS from every letter that is not in the subset.
		// The comment "只遍历不在 sub 中的字母" again means "only traverse letters not in sub".
		for i, c := range color {
			if c == 0 && (sub>>i)&1 == 0 && dfs(i) {
				return true
			}
		}
		// If no cycle is found, return false.
		return false
	}

	// ----------------------------
	// Step 3: Enumerate All Subsets of the Letters in 'all'
	// ----------------------------
	// set: a map that will store all submasks (as keys) that yield an acyclic graph
	// when the letters in the submask are considered “doubled”.
	set := map[int]struct{}{}
	// minSize tracks the minimum number of letters that are doubled (the minimal subset size).
	minSize := math.MaxInt

	// Enumerate all submasks of 'all'. The iteration technique "sub = (sub - 1) & all"
	// efficiently iterates over every subset of the bitmask 'all'.
	// Start with sub equal to all.
	for sub, ok := all, true; ok; ok = sub != all {
		// size: number of letters in this submask.
		size := bits.OnesCount(uint(sub))
		// 剪枝: "如果 size > minSize 就不需要判断了" means "if the size is greater than the current minimum, skip further checking".
		if size <= minSize && !hasCycle(sub) {
			// If a smaller submask (i.e. fewer doubled letters) is found,
			// update minSize and clear the current set of solutions.
			if size < minSize {
				minSize = size
				// clear(map) is a built-in function in Go 1.18+ that clears the map.
				clear(set)
			}
			// Record the current submask as a valid solution.
			set[sub] = struct{}{}
		}
		// Move to the next submask.
		sub = (sub - 1) & all
	}

	// ----------------------------
	// Step 4: Build the Final Answer
	// ----------------------------
	// For every valid submask in set, construct a frequency vector of length 26.
	// For a given letter i:
	//   - all>>i & 1 evaluates to 1 if letter i is present in any word (i.e. in 'all'); otherwise 0.
	//   - sub>>i & 1 evaluates to 1 if letter i is also in the submask (i.e. chosen to have frequency 2); otherwise 0.
	// The final frequency for letter i becomes the sum, which is either 0, 1, or 2.
	ans := make([][]int, 0, len(set)) // Preallocate space for the answer.
	for sub := range set {
		cnt := make([]int, 26)
		for i := 0; i < 26; i++ {
			// Compute the frequency as explained.
			cnt[i] = ((all >> i) & 1) + ((sub >> i) & 1)
		}
		ans = append(ans, cnt)
	}
	return ans
}
