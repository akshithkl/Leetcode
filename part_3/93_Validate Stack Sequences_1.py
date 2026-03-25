class Solution:
    def validateStackSequences(self, pushed, popped):
        stack = []

        for v in pushed:
            stack.append(v)

            while stack and popped and stack[-1] == popped[0]:
                stack.pop()
                popped.pop(0)
        
        if not stack:
            return True 
        else:
            return False

pushed = [1,2,3,4,5]
popped = [4,5,3,2,1]

solution = Solution()
print(solution.validateStackSequences(pushed, popped))