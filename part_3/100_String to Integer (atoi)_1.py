class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)
        
        # 1. Skip leading spaces
        while i < n and s[i] == ' ':
            i += 1
        
        # 2. Handle sign
        sign = 1
        if i < n and (s[i] == '+' or s[i] == '-'):
            if s[i] == '-':
                sign = -1
            i += 1
        
        # 3. Convert digits
        num = 0
        while i < n and s[i].isdigit():
            digit = int(s[i])
            
            # 4. Handle overflow BEFORE multiplying
            if num > (2**31 - 1 - digit) // 10:
                if sign == -1:
                    return -2**31  
                else:
                    return 2**31 - 1
            
            num = num * 10 + digit
            i += 1
        
        return sign * num
    
s = "-91283472332"
a = Solution()
print(a.myAtoi(s))



# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | **Problem Type**     | String to Integer Conversion           |
# | **Array Type**       | Array of Characters                    |
# | **Algorithm**        | Linear Scan with Overflow Handling     |
# | **Approach**         | Simulate atoi step-by-step parsing     |
# | **Technique**        | String Parsing + Mathematical Bounds   |
# | **Time Complexity**  | O(n)                                   |
# | **Space Complexity** | O(1)                                   |