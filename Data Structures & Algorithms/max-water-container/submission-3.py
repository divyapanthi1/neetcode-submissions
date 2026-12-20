class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights)-1
        maxArea = 0

        while(i<j):
            length = min(heights[i], heights[j])
            breadth = j - i
            area = length * breadth

            if area>maxArea:
                maxArea = area

            if heights[i] < heights[j]:
                i = i+1
            else:
                j = j-1
                
        return maxArea