class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s for s in s if s.isalnum())
        print(s)

        count = int(len(s)/2)
        if len(s) == 0:
            return True
        elif s[0].upper() != s[-1].upper():
            return False
        else:
            if s[0:count].upper() == s[-1:-count-1:-1].upper():
                return True
            else: 
                return False
    
