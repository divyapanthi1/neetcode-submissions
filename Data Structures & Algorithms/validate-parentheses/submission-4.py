class Solution:
    def isValid(self, s: str) -> bool:
        hashMap = {
            ')': '(',
            '}': '{',
            ']':'['
        }
        
        stack  = []
        for i in s:
            if i not in hashMap:
                stack.append(i)
            else:
                if not stack:
                    return False
                if (stack.pop() != hashMap[i]):
                    return False
        if stack:
            return False
        return True