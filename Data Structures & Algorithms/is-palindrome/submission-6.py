class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        x = s.lower()
        while l < r:
            if not x[l].isalnum():
                print(x[l].isalnum())
                l += 1
            elif not x[r].isalnum():
                r -= 1
            elif x[r] == x[l]:
                l += 1
                r -= 1
            else:
                return False
            
         
        return True