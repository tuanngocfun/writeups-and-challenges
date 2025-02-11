from typing import List
# Algorithm Used: Binary Search + Greedy Approach
class Solution:
    def maxScore(self, points: List[int], moves: int) -> int:
        def is_valid(target):
            total_moves = required_moves = 0
            for i in range(n):
                if i == n - 1 and required_moves * points[i] >= target:
                    break
                required_moves = max((target + points[i] - 1) // points[i] - (required_moves + 1), 0)
                total_moves += required_moves * 2 + 1
                if total_moves > moves:
                    return False
            return total_moves <= moves

        n = len(points)
        left, right = 0, (moves + 1) // 2 * points[0]
        while left < right:
            mid = (left + right + 1) // 2
            if is_valid(mid):
                left = mid
            else:
                right = mid - 1
        return left
