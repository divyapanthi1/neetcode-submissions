class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashMap = {}
        if len(s) != len(t):
            return False
        else:
            for i in s:
                if i not in hashMap:
                    hashMap[i] = 1
                else:
                    hashMap[i] += 1

            print(f"Yaha nira ko hashmap {hashMap}")
            
            for j in t:
                if j not in hashMap:
                    print("yaha")
                    return False
                else:
                    hashMap[j] -= 1
                    if hashMap[j] <0:
                        print("haina yaha")
                        return False
            print(f"aalu hashmap {hashMap}")

            for k in hashMap.values():
                if k != 0: 
                    print("tori yaha")
                    return False
                
            print(f"whuhuhuu hashmap {hashMap}")

            return True
                

