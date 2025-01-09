class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # Early exit if lengths don't match
        if len(s1) + len(s2) != len(s3):
            return False
        
        # DP table initialization
        dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
        dp[0][0] = True  # Both strings are empty
        
        # Fill DP table
        for i in range(len(s1) + 1):
            for j in range(len(s2) + 1):
                if i > 0:
                    dp[i][j] = dp[i][j] or (dp[i-1][j] and s1[i-1] == s3[i+j-1])
                if j > 0:
                    dp[i][j] = dp[i][j] or (dp[i][j-1] and s2[j-1] == s3[i+j-1])
        
        return dp[len(s1)][len(s2)]

