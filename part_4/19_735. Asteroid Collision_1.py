class Solution:
    def asteroidCollision(self, asteroids):
        stack = []

        for v in asteroids:
            while stack and stack[-1] > 0 and v < 0 and stack[-1] < -v:
                stack.pop()
            
            if stack and v < 0 and stack[-1] > 0:
                if stack[-1] == -v:
                    stack.pop()
            
            else:
                stack.append(v)
        
        return stack

# asteroids = [8, -8]
asteroids = [3, 5 , -6, 2, -1, 4]
solution = Solution()
print(solution.asteroidCollision(asteroids))  

# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | Problem Type         | Simulation / Stack                     |
# | Array Type           | Linear Array                           |
# | Algorithm            | Monotonic Stack                        |
# | Approach             | Stack-based collision simulation       |
# | Technique            | Conditional popping (conflict resolve) |
# | Time Complexity      | O(n)                                   |
# | Space Complexity     | O(n)                                   |