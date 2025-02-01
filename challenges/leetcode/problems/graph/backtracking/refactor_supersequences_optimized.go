package supersequences

import (
	"math"
	"math/bits"
)

/*
Refactor this method to reduce its Cognitive Complexity from 30 to the 15 allowed. [+15 locations]sonarqube(go:S3776)

supersequences computes all minimal frequency assignments as a slice of 26-length vectors.
Each vector represents the frequency (either 1 or 2) of each letter from 'a' to 'z'.
Letters not present in the input words remain 0.
*/
func refactorSupersequences(words []string) [][]int {
	all, graph := buildGraph(words)
	hasCycle := createCycleChecker(graph)
	validMasks := findValidSubmasks(all, hasCycle)
	return buildFrequencyVectors(all, validMasks)
}

// buildGraph collects all letters from the input words and constructs the directed edges.
// Returns a bitmask ("all") of involved letters, and a graph adjacency list of size 26.
func buildGraph(words []string) (int, [26][]int) {
	var graph [26][]int
	mask := 0
	for _, s := range words {
		x, y := int(s[0]-'a'), int(s[1]-'a')
		mask |= 1<<x | 1<<y
		graph[x] = append(graph[x], y)
	}
	return mask, graph
}

// createCycleChecker returns a function that checks if, given a subset (submask) of letters
// chosen to have frequency=2, the remaining graph has a directed cycle.
func createCycleChecker(graph [26][]int) func(int) bool {
	return func(sub int) bool {
		var color [26]int8 // 0=unvisited, 1=visiting, 2=done
		for i := 0; i < 26; i++ {
			if color[i] == 0 && (sub>>i)&1 == 0 {
				if detectCycle(i, sub, &color, graph) {
					return true
				}
			}
		}
		return false
	}
}

// detectCycle runs DFS to see if there's a cycle starting from x among letters not in 'sub'.
func detectCycle(x, sub int, color *[26]int8, graph [26][]int) bool {
	color[x] = 1 // visiting
	for _, y := range graph[x] {
		if (sub>>y)&1 > 0 {
			continue // ignore letters in 'sub'
		}
		if color[y] == 1 || (color[y] == 0 && detectCycle(y, sub, color, graph)) {
			return true
		}
	}
	color[x] = 2 // done
	return false
}

// findValidSubmasks enumerates all subsets of 'all' letters. For each, it checks if
// setting those letters' frequency to 2 still avoids cycles. It keeps only those subsets
// with the minimal number of doubled letters.
func findValidSubmasks(all int, hasCycle func(int) bool) map[int]struct{} {
	valid := make(map[int]struct{})
	minSize := math.MaxInt

	// Standard bitmask subset enumeration: iterate from 'all' down to 0.
	for sub, keepGoing := all, true; keepGoing; keepGoing = (sub != all) {
		size := bits.OnesCount(uint(sub))
		if size <= minSize && !hasCycle(sub) {
			if size < minSize {
				minSize = size
				clear(valid) // Go >= 1.18
			}
			valid[sub] = struct{}{}
		}
		sub = (sub - 1) & all
	}
	return valid
}

// buildFrequencyVectors constructs the final list of 26-length frequency arrays
// from each valid submask, where the bitmask sub indicates which letters have frequency=2.
func buildFrequencyVectors(all int, validMasks map[int]struct{}) [][]int {
	results := make([][]int, 0, len(validMasks))
	for sub := range validMasks {
		freq := make([]int, 26)
		for i := 0; i < 26; i++ {
			// freq[i] = 1 if letter i is in 'all', plus 1 more if letter i is in 'sub'.
			freq[i] = ((all >> i) & 1) + ((sub >> i) & 1)
		}
		results = append(results, freq)
	}
	return results
}
