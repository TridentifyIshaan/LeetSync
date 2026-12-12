class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        Max = float("-inf")
        total = 0
        for i in range(n):
            total += nums[i]
            Max = max(Max,total)
            if total < 0:
                total = 0
        return Max