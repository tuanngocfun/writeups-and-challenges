package bidirectional

import (
    "testing"
)

func Test_ladderLength(t *testing.T) {
    tests := []struct {
        name      string
        beginWord string
        endWord   string
        wordList  []string
        want      int
    }{
        {
            name:      "Case 1: hit -> cog",
            beginWord: "hit",
            endWord:   "cog",
            wordList:  []string{"hot", "dot", "dog", "lot", "log", "cog"},
            want:      5, // hit -> hot -> dot -> dog -> cog
        },
        {
            name:      "Case 2: hit -> cog (endWord not in wordList)",
            beginWord: "hit",
            endWord:   "cog",
            wordList:  []string{"hot", "dot", "dog", "lot", "log"},
            want:      0, // No valid transformation sequence
        },
        {
            name:      "Case 3: a -> c",
            beginWord: "a",
            endWord:   "c",
            wordList:  []string{"a", "b", "c"},
            want:      2, // a -> c
        },
        {
            name:      "Case 4: single letter words",
            beginWord: "a",
            endWord:   "b",
            wordList:  []string{"a", "b", "c"},
            want:      2, // a -> b
        },
        {
            name:      "Case 5: no transformation possible",
            beginWord: "abc",
            endWord:   "xyz",
            wordList:  []string{"def", "ghi", "jkl"},
            want:      0, // No valid transformation sequence
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            if got := ladderLength(tt.beginWord, tt.endWord, tt.wordList); got != tt.want {
                t.Errorf("ladderLength(%v, %v, %v) = %v, want %v",
                    tt.beginWord, tt.endWord, tt.wordList, got, tt.want)
            }
        })
    }
}

func Benchmark_ladderLength(b *testing.B) {
    largeWordList := make([]string, 5000)
    for i := 0; i < 5000; i++ {
        largeWordList[i] = "word" + string(rune(i%26+'a'))
    }

    beginWord := "start"
    endWord := "end"
    for i := 0; i < b.N; i++ {
        _ = ladderLength(beginWord, endWord, largeWordList)
    }
}
