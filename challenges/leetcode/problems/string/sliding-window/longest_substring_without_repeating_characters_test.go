package slidingwindow

import (
    "testing"
)

func TestLengthOfLongestSubstring(t *testing.T) {
    testCases := []struct {
        s        string
        expected int
    }{
        {"abcabcbb", 3},  // Case 1: Example with repeated characters
        {"bbbbb", 1},     // Case 2: All characters the same
        {"pwwkew", 3},    // Case 3: Overlapping substrings
        {"", 0},          // Case 4: Empty string
        {"abcdef", 6},    // Case 5: All unique characters
        {"abba", 2},      // Case 6: Palindrome-like structure
    }

    for _, tc := range testCases {
        result := lengthOfLongestSubstring(tc.s)
        if result != tc.expected {
            t.Errorf("Failed for input %q: expected %d, got %d", tc.s, tc.expected, result)
        }
    }
}

func BenchmarkLengthOfLongestSubstring(b *testing.B) {
    s := "a" + string(make([]byte, 9999, 9999)) + "b" + string(make([]byte, 9999, 9999)) // Large test case with 20,000 characters

    for i := 0; i < b.N; i++ {
        lengthOfLongestSubstring(s)
    }
}
