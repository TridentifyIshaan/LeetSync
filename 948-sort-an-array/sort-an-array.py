class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def merge(l, r):
            result = []
            i, j = 0, 0
            n, m = len(l), len(r)
            while i < n and j < m:
                if l[i] <= r[j]:
                    result.append(l[i])
                    i+=1
                else:
                    result.append(r[j])
                    j+=1
            while i<n:
                result.append(l[i])
                i+=1
            while j<m:
                result.append(r[j])
                j+=1
            return result
    
        if len(nums) <= 1: # base case
            return nums
        mid = len(nums)//2
        l_arr = nums[:mid]
        r_arr = nums[mid:]
        l_arr = self.sortArray(l_arr)
        r_arr = self.sortArray(r_arr)
        return merge(l_arr, r_arr)