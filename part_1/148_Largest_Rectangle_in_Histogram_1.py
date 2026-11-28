class Solution:
    def largestRectangleArea(self, heights) -> int:
        LargeHist = 0
        heights.append(0)
        stack = []

        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                h = heights[stack.pop()]

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i
                
                LargeHist = max(LargeHist, h * width)
            
            stack.append(i)
        
        return LargeHist

# heights = [2,1,5,6,2,3]
heights = [7, 9, 6]
print(Solution().largestRectangleArea(heights))


# | Category       | Name                                                             |
# | -------------- | ---------------------------------------------------------------- |
# | Data Structure | Stack (Monotonic Stack)                                          |
# | Pattern        | Greedy + Stack                                                   |
# | Strategy       | Simulate histogram processing while maintaining increasing order |
# | Optimization   | Lazy Evaluation of Width using stored indices                    |
