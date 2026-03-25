class Solution:
    def twoSum(self, numbers, target: int):
        left = 0 
        right = len(numbers) - 1

        while right > left:
            value = numbers[right] + numbers[left]
            if value == target:
                return [left + 1, right + 1]
            elif value > target:
                right -= 1      
            else:
                left += 1     
        
    
numbers = [2,7,11,15]
target = 9
obj = Solution()
print(obj.twoSum(numbers, target))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | Array Manipulation           |
# | **Algorithm**        | Two Pointers                 |
# | **Data Structure**   | Array for input, Integer variables for pointers |
# | **Goal**             | Find two numbers in a sorted array that add up to a target value and return their indices (1-based). |
# | **Time Complexity**  | O(n)                         |       
# | **Space Complexity** | O(1)                         |