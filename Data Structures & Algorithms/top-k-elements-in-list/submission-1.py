class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        frequentElementArray = []
        for i in nums:
            if i not in hashMap:
                hashMap[i] = 1
            else:
                hashMap[i] += 1

        sortedHashmap = sorted(hashMap, key = hashMap.get, reverse= True)

        for j in range(0,k):
            frequentElementArray.append(sortedHashmap[j])

        return frequentElementArray


        