class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for word in strs:
            lengthOfWord = len(word)
            encodedString = encodedString+f"{lengthOfWord}"+"@"+word
        return encodedString
            


    def decode(self, s: str) -> List[str]:
        decodedArray = []
        i = 0
        j = i+1
        
        while(i<len(s)):
            count = int(s[i:j])
            print(type(count))
            if s[j] == "@":
                word = s[j+1:j+1+count]
                decodedArray.append(word)
                i = j+1+count
                j = i+1
            else:
                j = j+1

        return decodedArray
            


            
        

