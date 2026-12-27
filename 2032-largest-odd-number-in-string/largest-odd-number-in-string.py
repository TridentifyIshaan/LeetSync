class Solution:
    def largestOddNumber(self, num: str) -> str:
        n = len(num)
        for i in range(n-1,-1,-1):
            if int(num[i])%2 == 1: # remainder 1 when dividing by 2 -> odd
                return num[0:i+1]
        return ""