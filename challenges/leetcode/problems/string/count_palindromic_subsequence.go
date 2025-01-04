package string

func countPalindromicSubsequence(s string) int {
	res := 0

	// Iterate over each character as a candidate for first and last position
	for _, ch := range uniqueChars(s) {
		first := indexOf(s, ch)
		last := lastIndexOf(s, ch)

		if first+1 < last {
			// Find unique characters between first and last occurrence
			middleChars := make(map[byte]struct{})
			for i := first + 1; i < last; i++ {
				middleChars[s[i]] = struct{}{}
			}
			res += len(middleChars)
		}
	}
	return res
}

func uniqueChars(s string) []byte {
	seen := make(map[byte]struct{})
	for i := 0; i < len(s); i++ {
		seen[s[i]] = struct{}{}
	}
	result := make([]byte, 0, len(seen))
	for ch := range seen {
		result = append(result, ch)
	}
	return result
}

func indexOf(s string, ch byte) int {
	for i := 0; i < len(s); i++ {
		if s[i] == ch {
			return i
		}
	}
	return -1
}

func lastIndexOf(s string, ch byte) int {
	for i := len(s) - 1; i >= 0; i-- {
		if s[i] == ch {
			return i
		}
	}
	return -1
}

