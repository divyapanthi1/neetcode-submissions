class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}
        # buckets =[[]]*(len(nums)+1)
        buckets = [[] for i in range(0,len(nums)+1)]
        result = []

        for i in nums:
            if i not in hashMap:
                hashMap[i] = 1
            else:
                hashMap[i] += 1
        
        for j in hashMap:
            buckets[hashMap[j]].append(j)
        
        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result    



            


