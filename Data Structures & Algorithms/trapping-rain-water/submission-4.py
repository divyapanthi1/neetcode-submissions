class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0] * len(height)
        right = [0] * len(height)

        leftMax = 0
        rightMax = 0
        
        totalAmountOfWaterTrapped = 0
        i = 0
        j = len(height) - 1

        while(i<len(height)):
            left[i] = leftMax
            leftMax = max(leftMax, height[i])

            right[j-i] = rightMax
            rightMax = max(rightMax, height[j-i])

            i = i+1
            
        for i in range(0, len(height)):
            currentWaterTrapped = 0
            baseline = min(left[i], right[i])
            currentWaterTrapped = baseline - height[i]

            if currentWaterTrapped < 0:
                currentWaterTrapped = 0
                
            totalAmountOfWaterTrapped = currentWaterTrapped + totalAmountOfWaterTrapped
        
        return totalAmountOfWaterTrapped

            
            

        


