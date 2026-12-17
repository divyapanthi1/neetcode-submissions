class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0]* len(height)
        right = [0] * len(height)

        i = 0
        j = len(height)-1

        left_max = 0
        right_max = 0
        trapWater = 0

        for i in range(0,len(height)):
            left[i] = left_max
            left_max = max(left_max, height[i])

            right[j-i] = right_max
            right_max = max(right_max,height[j-i])


        for i in range(0,len(height)):
            currentWater = 0
            baseline = min(left[i], right[i])
            currentWater = baseline - height[i]

            if currentWater < 0:
                currentWater = 0

            trapWater += currentWater

        return trapWater


        