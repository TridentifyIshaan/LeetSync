class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        dict = {}
        for i in range(n):
            remaining = target - nums[i]
            if remaining in dict:
                return [dict[remaining], i]
            dict[nums[i]] = i # Set index as key