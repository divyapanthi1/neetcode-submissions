class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        #[20,4,10,3,5]    
        #2
        maxLength = 0
        current_length = 0
        for i in nums:
            if i-1 not in nums:
                current_number = i
                current_length = 1
                while current_number+1 in nums:
                    current_number = current_number+1
                    current_length = current_length+1
                if current_length > maxLength:
                    maxLength = current_length                        
        return maxLength


                



        

        