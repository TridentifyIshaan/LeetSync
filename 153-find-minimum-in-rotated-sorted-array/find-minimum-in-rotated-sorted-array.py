class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        Min = float("inf")
        l = 0
        r = n-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid] <= nums[r]:
                Min = min(Min,nums[mid])
                r = mid-1
            else:
                Min = min(Min,nums[l])
                l = mid+1
        return Min