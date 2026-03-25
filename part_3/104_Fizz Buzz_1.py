class Solution:
    def fizzBuzz(self, n: int) :
        res = [str(num) for num in range(1, n+1)]

        for num in range(1, n+1): 
            if num % 3 == 0 and num % 5 == 0:
                res[num-1] =  "FizzBuzz"
            
            elif num % 3 == 0:
                res[num-1] =  "Fizz"
            
            elif num % 5 == 0:
                res[num-1] =  "Buzz"
        
        return res

n = 15
obj = Solution()
print(obj.fizzBuzz(n))  

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | String Manipulation           |
# | **Algorithm**        |  Iteration + Conditional Logic           |
# | **Data Structure**   | List for storing results       |
# | **Goal**             | Generate a list of strings representing numbers from 1 to n, with specific substitutions for multiples of 3 and 5. |
# | **Time Complexity**  | O(n)                         |   
# | **Space Complexity** | O(n)                         |