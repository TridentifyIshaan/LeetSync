class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # Do not return anything, modify nums in-place instead.
        n = len(nums)
        for i in range(n):
            if nums[i] == 0:
                break
        if n <= 1 or i == n:
            return
        j = i+1
        while j<n:
            if nums[j] != 0:
                nums[i],nums[j] = nums[j],nums[i]
                i+=1
            j+=1