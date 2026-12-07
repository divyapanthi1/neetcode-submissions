class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for word in strs:
            lengthOfString = len(word)
            encodedString = encodedString+f"{lengthOfString}"+ "@"+word
            
        return encodedString
    
    def decode(self, s: str) -> List[str]:
        decodedArray = []
        i = 0
        j = i+1
        while(i<len(s)):
            count = int(s[i:j])
            #print("asdfghjkl")
            #print(f"The count is{count}")
            if s[j] == "@":
                print(f"hehehehe {s[j+1:j+1+count]}")
                decodedArray.append(s[j+1:j+1+count])
                i=j+1+count
                j=i+1                
            else:
                j += 1
        return decodedArray
            
        
