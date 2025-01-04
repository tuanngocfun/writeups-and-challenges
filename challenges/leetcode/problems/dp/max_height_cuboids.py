class Solution(object):
    def maxHeight(self, A):
        A = list(map(sorted, A))  # Sort dimensions of each cuboid
        A = [[0, 0, 0]] + sorted(A)  # Add a virtual (0,0,0) base cuboid and sort cuboids
        dp = [0] * len(A)  # DP array to store max stack height

        for j in range(1, len(A)):
            for i in range(j):  # Compare all i < j to see if i can stack on j
                if A[i][0] <= A[j][0] and A[i][1] <= A[j][1] and A[i][2] <= A[j][2]:
                    dp[j] = max(dp[j], dp[i] + A[j][2])  # Update DP value

        return max(dp)  # Return the max stack height

