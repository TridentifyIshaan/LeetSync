class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n = len(nums)
        S = set()
        for i in range(n):
            S.add(nums[i])
        longest = 0
        for j in S:
            if j-1 not in S:
                x = j
                count = 1
                while x+1 in S:
                    count+=1
                    x+=1
                longest = max(longest,count)
        return longest