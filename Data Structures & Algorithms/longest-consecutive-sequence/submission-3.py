class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)

        max_length = 0
        current_length = 0
        for i in nums:
            if i-1 not in nums:
                current_number = i
                current_length = 1

                while current_number+1  in nums:
                    current_number += 1
                    current_length += 1

                if current_length> max_length:
                    max_length = current_length
            
        return max_length

                

