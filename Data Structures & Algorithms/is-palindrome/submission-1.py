class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s for s in s if s.isalnum())
        reversedString = s[::-1]

        if(s.upper()==reversedString.upper()):
            return True
        else:
            return False
    