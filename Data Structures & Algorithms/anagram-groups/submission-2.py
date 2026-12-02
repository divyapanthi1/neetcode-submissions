class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = {}
        for i in strs:
            sorted_word = "".join(sorted(i))

            if sorted_word not in hashMap:
                hashMap[sorted_word] = []
           
            hashMap[sorted_word].append(i)
        
        return list(hashMap.values())