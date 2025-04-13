from typing import List

class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        remainder = sum(nums) % k
        if remainder == 0:
            return 0
        nums.sort(reverse=True)
        ops = 0
        for i in range(len(nums)):
            decrease = min(nums[i], remainder)
            ops += decrease
            remainder -= decrease
            if remainder == 0:
                break
        return ops

