class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s for s in s if s.isalnum())
        palindromeString = ""
        i = 0
        j = -1
        while(i<len(s)):
            if s[i].upper() == s[j].upper():
                palindromeString = palindromeString + s[i]
                print(f"this is {palindromeString}")
            
            i = i+1
            j = j-1

        if palindromeString == s:
            return True
        else:
             return False
           