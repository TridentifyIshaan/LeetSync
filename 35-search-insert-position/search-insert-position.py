class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        lb = n
        l = 0
        r = n - 1
        while l <= r:
            mid = (l+r)//2
            if nums[mid] >= target:
                lb = mid
                r = mid - 1
            else:
                l = mid + 1
        return lb