class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
        
        def func(l: int, r: int) -> bool:
            if l >= r:
                return True
            if cleaned[l] != cleaned[r]:
                return False
            return func(l+1,r-1)
        return func(0,len(cleaned)-1)