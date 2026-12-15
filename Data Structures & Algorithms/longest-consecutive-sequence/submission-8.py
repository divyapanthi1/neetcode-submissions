class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        current_length = 0
        max_length = 0
        for i in nums:
            if i-1 not in nums:
                current_num = i
                current_length = 1

                while current_num + 1 in nums:
                    current_num += 1
                    current_length += 1
                    
                if current_length > max_length:
                    max_length = current_length

        return max_length
            
            

        