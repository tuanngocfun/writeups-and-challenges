package bidirectional

import "unicode/utf8"

func ladderLength(beginWord string, endWord string, wordList []string) int {
    wordSet := make(map[string]struct{})
    for _, word := range wordList {
        wordSet[word] = struct{}{}
    }

    // If endWord is not in the wordList, return 0
    if _, exists := wordSet[endWord]; !exists {
        return 0
    }

    front := map[string]struct{}{beginWord: {}}
    back := map[string]struct{}{endWord: {}}
    wordLength := utf8.RuneCountInString(beginWord)
    steps := 1

    for len(front) > 0 && len(back) > 0 {
        // Always expand the smaller set for efficiency
        if len(front) > len(back) {
            front, back = back, front
        }

        nextLevel := make(map[string]struct{})
        for word := range front {
            for i := 0; i < wordLength; i++ {
                for c := 'a'; c <= 'z'; c++ {
                    newWord := word[:i] + string(c) + word[i+1:]
                    if _, exists := back[newWord]; exists {
                        return steps + 1
                    }
                    if _, exists := wordSet[newWord]; exists {
                        nextLevel[newWord] = struct{}{}
                        delete(wordSet, newWord) // Mark as visited
                    }
                }
            }
        }

        front = nextLevel
        steps++
    }

    return 0
}
