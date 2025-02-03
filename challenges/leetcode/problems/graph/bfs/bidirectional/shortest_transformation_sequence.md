# Word Ladder Problem

## Problem Statement
A transformation sequence from word `beginWord` to word `endWord` using a dictionary `wordList` is a sequence of words `beginWord -> s1 -> s2 -> ... -> sk` such that:

1. Every adjacent pair of words differs by a single letter.
2. Every `si` for `1 <= i <= k` is in `wordList`. Note that `beginWord` does not need to be in `wordList`.
3. `sk == endWord`

Given two words, `beginWord` and `endWord`, and a dictionary `wordList`, return the number of words in the shortest transformation sequence from `beginWord` to `endWord`, or `0` if no such sequence exists.

### Example 1:
#### Input:
```python
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log","cog"]
```
#### Output:
```python
5
```
#### Explanation:
One shortest transformation sequence is `"hit" -> "hot" -> "dot" -> "dog" -> "cog"`, which is `5` words long.

### Example 2:
#### Input:
```python
beginWord = "hit"
endWord = "cog"
wordList = ["hot","dot","dog","lot","log"]
```
#### Output:
```python
0
```
#### Explanation:
The endWord "cog" is not in `wordList`, therefore there is no valid transformation sequence.

## Constraints:
- `1 <= beginWord.length <= 10`
- `endWord.length == beginWord.length`
- `1 <= wordList.length <= 5000`
- `wordList[i].length == beginWord.length`
- `beginWord`, `endWord`, and `wordList[i]` consist of lowercase English letters.
- `beginWord != endWord`
- All the words in `wordList` are unique.

## Problem Analysis
This problem can be modeled as a graph traversal problem where:
- Each word in the `wordList` is a node.
- Two words are connected by an edge if they differ by exactly one letter.
- We need to find the shortest path from `beginWord` to `endWord` in this graph.

A standard algorithm for finding the shortest path in an unweighted graph is **Breadth-First Search (BFS)**. However, a **Bidirectional BFS** is more efficient, as it searches from both the start (`beginWord`) and goal (`endWord`) simultaneously, reducing the search space.

## Step-by-Step Instructions
1. Convert `wordList` into a **set** for quick lookup.
2. Check if `endWord` exists in `wordList`. If not, return `0` immediately.
3. Use **two sets** (`front` and `back`) to store the words at the current level of BFS.
4. Perform BFS expansion:
    - Always expand the smaller set first for efficiency.
    - Generate all possible one-letter transformations.
    - If any transformation exists in the opposite set, return the number of steps taken + 1.
    - Otherwise, continue expanding the next level of BFS.
5. If BFS completes without finding `endWord`, return `0`.

## Pseudocode
```python
function ladderLength(beginWord, endWord, wordList):
    wordSet = set(wordList)
    if endWord not in wordSet:
        return 0

    front = {beginWord}
    back = {endWord}
    word_length = len(beginWord)
    steps = 1

    while front and back:
        if len(front) > len(back):
            swap(front, back)

        next_level = set()
        wordSet -= front

        for word in front:
            for i in range(word_length):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    new_word = word[:i] + c + word[i+1:]
                    if new_word in back:
                        return steps + 1
                    if new_word in wordSet:
                        next_level.add(new_word)
        
        front = next_level
        steps += 1

    return 0
```

## Code Implementation
```python
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        front = {beginWord}
        back = {endWord}
        word_length = len(beginWord)
        steps = 1

        while front and back:
            if len(front) > len(back):
                front, back = back, front  # Always expand the smaller set

            next_level = set()
            wordSet -= front  # Remove visited words

            for word in front:
                for i in range(word_length):
                    for c in 'abcdefghijklmnopqrstuvwxyz':
                        new_word = word[:i] + c + word[i+1:]
                        if new_word in back:
                            return steps + 1
                        if new_word in wordSet:
                            next_level.add(new_word)

            front = next_level
            steps += 1

        return 0
```

## Code Explanation
1. **Preprocessing:**
   - Convert `wordList` into a `set` for O(1) lookups.
   - If `endWord` is not in `wordSet`, return `0` immediately.

2. **Bidirectional BFS Initialization:**
   - `front` represents the forward search.
   - `back` represents the backward search.
   - `steps` keeps track of the transformation count.

3. **BFS Expansion:**
   - Always expand the smaller set to optimize performance.
   - Generate all possible transformations for each word.
   - If a transformation exists in the opposite set, return `steps + 1`.
   - Otherwise, continue expanding.

4. **Return 0 if no path is found.**

## Time and Space Complexity
- **Time Complexity:**
  - Each word has at most `26 * word_length` transformations.
  - The worst case is visiting all words in `wordList`, leading to `O(26 * word_length * n) ≈ O(n * word_length)`.
  - However, bidirectional BFS reduces this significantly to approximately `O(n * word_length / 2)`, making it more efficient.

- **Space Complexity:**
  - `O(n)`, where `n` is the number of words in `wordList`, since we store words in sets.
  
## Summary
- **Why BFS?** BFS ensures we find the shortest path in an unweighted graph.
- **Why Bidirectional BFS?** It reduces search space and improves efficiency.
- **Edge Cases Handled:**
  - `endWord` not in `wordList` → return `0`
  - Single-character words handled correctly.
  - Large `wordList` efficiently searched using sets.

This approach ensures the shortest transformation sequence is found optimally.


