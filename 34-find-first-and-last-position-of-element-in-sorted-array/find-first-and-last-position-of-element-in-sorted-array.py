class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def lowerBound(nums,target):
            n = len(nums)
            lb = n
            l = 0
            r = n-1
            while l <= r:
                mid = (l+r)//2
                if nums[mid] >= target:
                    lb = mid
                    r = mid-1
                else:
                    l = mid+1
            return lb    

        def upperBound(nums,target):
            n = len(nums)
            ub = n # change lb to ub
            l = 0
            r = n-1
            while l <= r:
                mid = (l+r)//2
                if nums[mid] > target: # removed = sign
                    ub = mid
                    r = mid-1
                else:
                    l = mid+1
            return ub
        
        lb = lowerBound(nums,target)
        if lb == len(nums) or nums[lb] != target:
            return [-1,-1]
        ub = upperBound(nums,target)
        return [lb,ub-1]