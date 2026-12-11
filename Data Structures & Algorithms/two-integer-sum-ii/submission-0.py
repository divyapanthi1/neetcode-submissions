class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1

        # for i in range(i, len(numbers)):
            # if numbers[i] + numbers[j] > target:
            #     print(f"the sum {numbers[i] +numbers[j]}")
            #     j = j-1
            # elif numbers[i] + numbers[j] < target:
            #     i = i+1
            # else:
            #     return [i,j]

        while(i<j):
            if numbers[i] + numbers[j] > target:
                j = j-1
            elif numbers[i] + numbers[j] < target:
                i = i+1
            else:
                return [i+1,j+1]

