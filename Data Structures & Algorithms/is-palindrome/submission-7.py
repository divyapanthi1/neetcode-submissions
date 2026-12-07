class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s for s in s if s.isalnum())
        print(f"The length of s is {s}")
        count = int(len(s)/2)
        if len(s) > 0:
            if s[0].upper() == s[-1].upper():
                if s[0:count].upper() == s[-1:-count-1:-1].upper():
                    return True
                else:
                    return False
            return False
        elif len(s) == 0:
            return True
        else:
            return False