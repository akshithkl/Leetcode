class Solution:
    def findEvenNumbers(self, digits):
        res = set()
        n = len(digits)

        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if i != j and j != k and i != k:
                        num = digits[i] * 100 + digits[j] * 10 + digits[k]
                        if num >= 100 and num % 2 == 0:
                            res.add(num)

        return sorted(res)
digits = [2,1,3,0]
print(Solution().findEvenNumbers(digits))   

# Approach/Technique: Brute Force with Set for Uniqueness
# Time Complexity: O(n^3)
# Space Complexity: O(1) (output space not considered)  
# where n is the length of the digits array
# n is at most 10, so O(n^3) is acceptable
# Note: Using a set to avoid duplicates, then sorting the result before returning
# Note: Ensure the hundreds place is not zero and the number is even
