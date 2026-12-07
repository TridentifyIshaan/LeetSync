class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
        def func(l: int, r: int) -> bool:
            while l <= r:
                if cleaned[l] != cleaned[r]:
                    return False
                l+=1
                r-=1
            return True
        return func(0,len(cleaned)-1)