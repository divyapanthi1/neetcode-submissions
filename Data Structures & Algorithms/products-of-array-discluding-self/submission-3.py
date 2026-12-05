class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lengthOfNum = len(nums)
        left = [0] * lengthOfNum
        right = [0] * lengthOfNum
        left_prod = 1
        right_prod = 1

        for i in range(0, lengthOfNum):
            left[i] = left_prod
            left_prod = left_prod * nums[i]
            #print(f"Left prod = {left_prod}")

            right[lengthOfNum-1-i] = right_prod
            right_prod = right_prod * nums[lengthOfNum-1-i]
            #print(f"Right prod = {left_prod}")

        return [left*right for left,right in zip(left,right)]




            