# 3435. Frequencies of Shortest Supersequences

**Status:** Solved  
**Difficulty:** Hard  
**Topics:** Graph Theory, Bitmasking, DFS, Topological Sorting  

---

## Problem Statement

You are given an array of strings `words`. Each string in `words` has length 2. A **shortest common supersequence (SCS)** is a string of minimum length that contains every string in `words` as a subsequence. However, if two SCSs are *permutations* of each other, they are considered the same.

Your task is to return **all** SCSs as a 2D array of integers `freqs` where each `freqs[i]` is an array of size 26. Each array represents the frequency of each letter in the lowercase English alphabet for a single SCS. In an SCS, every letter that appears in any of the words can have a frequency of **either 1 or 2** (letters not present have frequency 0).

### Examples

**Example 1:**

- **Input:** `words = ["ab","ba"]`
- **Output:**  
  ```  
  [
    [1,2,0,0,...,0],
    [2,1,0,0,...,0]
  ]
  ```  
- **Explanation:**  
  The two SCSs are `"aba"` and `"bab"`. Their corresponding frequency arrays are as shown.

**Example 2:**

- **Input:** `words = ["aa","ac"]`
- **Output:**  
  ```  
  [
    [2,0,1,0,...,0]
  ]
  ```  
- **Explanation:**  
  The two SCSs `"aac"` and `"aca"` are permutations of each other; hence only one frequency array is kept.

**Example 3:**

- **Input:** `words = ["aa","bb","cc"]`
- **Output:**  
  ```  
  [
    [2,2,2,0,...,0]
  ]
  ```  
- **Explanation:**  
  The only SCS (up to permutation) is `"aabbcc"`.

**Constraints:**

- `1 <= words.length <= 256`
- `words[i].length == 2`
- All strings in `words` altogether are composed of no more than 16 unique lowercase letters.
- All strings in `words` are unique.

---

## Analysis & Idea

The key insight is that since each input word has length 2, any valid SCS will have each involved letter appear **at most twice**. In fact, each SCS is uniquely determined by a **frequency assignment** where every letter is either absent (0), appears once (1), or appears twice (2). However, only letters that are present in any word (the union) have frequency 1 or 2.

The problem reduces to:

1. **Graph Construction:**  
   - For each word (of length 2), build a directed edge from the first letter to the second.  
   - This graph represents the ordering constraints the SCS must respect.

2. **Subset Enumeration (Bitmasking):**  
   - Let `all` be a bitmask representing all letters that appear in any word.  
   - Enumerate every subset `sub` of `all` (using bitmask techniques). A bit set in `sub` means that the corresponding letter appears twice (frequency = 2) in the candidate SCS; otherwise, it appears once.

3. **Cycle Detection (Topological Sort/DFS):**  
   - For a given frequency assignment (or corresponding bitmask `sub`), ignore letters that are “doubled” (treated as if they already have frequency 2) and check if the remaining graph (the partial order) is acyclic.  
   - Only if the graph is acyclic is it possible to produce an SCS respecting the ordering constraints.

4. **Minimality:**  
   - We seek **minimal frequency assignments**. In our enumeration, we track the subset(s) with the smallest number of letters doubled that still yield an acyclic graph.

5. **Result Construction:**  
   - For each valid submask, construct a 26-length frequency vector where for each letter:
     - If the letter is present in `all`, it gets a base frequency of 1.
     - If it is also in `sub`, add one more (total frequency 2).

---

## Instruction Steps

1. **Collect Letters and Build the Graph:**
   - Create a bitmask `all` of letters that appear in any word.
   - Build an adjacency list (`g`) where for every word `"xy"`, add an edge from `x` to `y`.

2. **Cycle Detection Function (`hasCycle`)**
   - Implement a DFS-based cycle detection that ignores nodes present in a given submask `sub`.
   - Mark nodes as unvisited, visiting, or finished.
   - If during DFS a node is encountered that is already in the recursion stack (visiting), a cycle exists.

3. **Enumerate All Subsets:**
   - Iterate over all submasks of `all` using a bitmask technique.
   - For each submask, if the number of doubled letters (bit count) is no greater than the current minimum and the candidate assignment yields an acyclic graph, record it.
   - Update the minimal count if a smaller valid assignment is found.

4. **Construct the Frequency Vectors:**
   - For every valid submask, we create a frequency vector of size 26. Each letter’s frequency is computed as:
     ```go
     frequency = ((all >> i) & 1) + ((sub >> i) & 1)
     ```
     This yields `0` (letter absent), `1` (present once), or `2` (present twice).

5. **Return the Answer:**
   - Return the list of all frequency vectors as the solution.

---

## Pseudocode

```plaintext
function supersequences(words):
    all = 0          // bitmask of all letters in words
    graph = array[26] of list
    for word in words:
        x = word[0] - 'a'
        y = word[1] - 'a'
        set bit x and y in all
        add edge x -> y in graph

    function hasCycle(sub):
        color = array[26] of 0  // 0: unvisited, 1: visiting, 2: finished

        function dfs(x):
            color[x] = 1
            for neighbor in graph[x]:
                if neighbor is in sub:
                    continue
                if color[neighbor] == 1 or (color[neighbor] == 0 and dfs(neighbor)):
                    return true
            color[x] = 2
            return false

        for each letter i:
            if letter i not in sub and color[i] == 0:
                if dfs(i) returns true:
                    return true
        return false
```

---


## Analysis & Idea

The key insight is that since each input word has length 2, any valid SCS will have each involved letter appear **at most twice**. In fact, each SCS is uniquely determined by a **frequency assignment** where every letter is either absent (0), appears once (1), or appears twice (2). However, only letters that are present in any word (the union) have frequency 1 or 2.

The problem reduces to:

1. **Graph Construction:**  
   - For each word (of length 2), build a directed edge from the first letter to the second.  
   - This graph represents the ordering constraints the SCS must respect.

2. **Subset Enumeration (Bitmasking):**  
   - Let `all` be a bitmask representing all letters that appear in any word.  
   - Enumerate every subset `sub` of `all` (using bitmask techniques). A bit set in `sub` means that the corresponding letter appears twice (frequency = 2) in the candidate SCS; otherwise, it appears once.

3. **Cycle Detection (Topological Sort/DFS):**  
   - For a given frequency assignment (or corresponding bitmask `sub`), ignore letters that are “doubled” (treated as if they already have frequency 2) and check if the remaining graph (the partial order) is acyclic.  
   - Only if the graph is acyclic is it possible to produce an SCS respecting the ordering constraints.

4. **Minimality:**  
   - We seek **minimal frequency assignments**. In our enumeration, we track the subset(s) with the smallest number of letters doubled that still yield an acyclic graph.

5. **Result Construction:**  
   - For each valid submask, construct a 26-length frequency vector where for each letter:
     - If the letter is present in `all`, it gets a base frequency of 1.
     - If it is also in `sub`, add one more (total frequency 2).

---

## Instruction Steps

1. **Collect Letters and Build the Graph:**
   - Create a bitmask `all` of letters that appear in any word.
   - Build an adjacency list (`g`) where for every word `"xy"`, add an edge from `x` to `y`.

2. **Cycle Detection Function (`hasCycle`)**
   - Implement a DFS-based cycle detection that ignores nodes present in a given submask `sub`.
   - Mark nodes as unvisited, visiting, or finished.
   - If during DFS a node is encountered that is already in the recursion stack (visiting), a cycle exists.

3. **Enumerate All Subsets:**
   - Iterate over all submasks of `all` using a bitmask technique.
   - For each submask, if the number of doubled letters (bit count) is no greater than the current minimum and the candidate assignment yields an acyclic graph, record it.
   - Update the minimal count if a smaller valid assignment is found.

4. **Construct the Frequency Vectors:**
   - For every valid submask, we create a frequency vector of size 26. Each letter’s frequency is computed as:
     ```go
     frequency = ((all >> i) & 1) + ((sub >> i) & 1)
     ```
     This yields `0` (letter absent), `1` (present once), or `2` (present twice).

5. **Return the Answer:**
   - Return the list of all frequency vectors as the solution.

---

## Go Code Implementation

### Main Solution

```go
package supersequences

import (
	"math"
	"math/bits"
)

// supersequences computes all minimal frequency assignments as a slice of 26-length vectors.
func supersequences(words []string) [][]int {
	// Step 1: Collect Letters and Build the Graph
	all := 0
	var g [26][]int
	for _, s := range words {
		x, y := int(s[0]-'a'), int(s[1]-'a')
		all |= 1<<x | 1<<y
		g[x] = append(g[x], y)
	}

	// Step 2: Define Cycle Detection for a Given Submask
	hasCycle := func(sub int) bool {
		var color [26]int8
		var dfs func(x int) bool
		dfs = func(x int) bool {
			color[x] = 1
			for _, y := range g[x] {
				if (sub>>y)&1 > 0 {
					continue
				}
				if color[y] == 1 || (color[y] == 0 && dfs(y)) {
					return true
				}
			}
			color[x] = 2
			return false
		}

		for i := 0; i < 26; i++ {
			if (sub>>i)&1 == 0 && color[i] == 0 {
				if dfs(i) {
					return true
				}
			}
		}
		return false
	}
}
```


