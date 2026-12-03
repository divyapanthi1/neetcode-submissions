class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lenNum = len(nums)
        left = [0]*lenNum
        right = [0]*lenNum
        left_prod = 1
        right_prod = 1

        for i in range(lenNum):
            left[i] = left_prod
            left_prod *= nums[i]
            right[lenNum-1-i] = right_prod
            right_prod *= nums[lenNum-1-i]
        
        return [left*right for left, right in zip(left, right)]
