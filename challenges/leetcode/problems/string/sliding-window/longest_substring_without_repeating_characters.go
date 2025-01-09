package slidingwindow

import "fmt"

func lengthOfLongestSubstring(s string) int {
    charSet := make(map[byte]bool) // Map to store unique characters
    l := 0                         // Start of the window
    maxLen := 0

    for r := 0; r < len(s); r++ {
        for charSet[s[r]] { // If character is in the set, shrink the window
            delete(charSet, s[l])
            l++
        }
        charSet[s[r]] = true // Add character to the set
        if r-l+1 > maxLen {  // Update the max length
            maxLen = r - l + 1
        }
    }

    return maxLen
}

func main() {
    // Example usage
    s := "abcabcbb"
    fmt.Println("Length of the longest substring:", lengthOfLongestSubstring(s))
}
