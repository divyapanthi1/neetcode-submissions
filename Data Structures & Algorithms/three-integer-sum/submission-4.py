class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        resultArray = []
        for i in range(0, len(nums)):
            j = i+1
            k = len(nums) - 1

            while(j<k):
                if nums[i] + nums[j] + nums[k] > 0:
                    k = k-1
                elif nums[i] + nums[j] + nums[k] < 0:
                    j = j+1
                else:
                    currentArray = [nums[i], nums[j], nums[k]]
                    j = j+ 1
                    #k = k-1
                    if currentArray not in resultArray:
                        resultArray.append(currentArray)

        return resultArray



                
