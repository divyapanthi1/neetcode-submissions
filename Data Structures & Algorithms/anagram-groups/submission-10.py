class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashMap = defaultdict(list)

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c)-ord('a')] += 1
            
            count = tuple(count)
            hashMap[count].append(s)

        return list(hashMap.values())
            
        
        