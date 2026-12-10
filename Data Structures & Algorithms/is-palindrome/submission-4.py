class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1 #len(s)-1 bez 

        while l < r:
            while l<r and not self.alphanum(s[l]):
                l += 1
            while l<r and not self.alphanum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l, r = l+1, r - 1
        return True


    #ord gives alphanum, and this is will check is c in upper case char, lowe and num resp
    def alphanum(self, c): 
        return (ord('A') <= ord(c) <= ord('Z') or 
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9')) 
        


        