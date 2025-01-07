class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()#store unique chars
        l = 0#start of the window
        max_len = 0

        for r in range(len(s)):
            while s[r] in char_set:#if char in set, shrink window
                char_set.remove(s[l])
                l += 1

            char_set.add(s[r])#add char to the set

            max_len = max(max_len, r - l + 1)#update the max len

        return max_len
