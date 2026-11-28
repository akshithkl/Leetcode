class Solution:
    def largestOddNumber(self, num: str) -> str:
        for i in range(len(num) - 1, -1, -1):
            if int(num[i]) % 2 == 1:  # check if odd
                return num[:i+1]
        return "" 
        
            

num = "10133890"
print(Solution().largestOddNumber(num))

# Main algorithm: Greedy
# Technique: Linear Search (Reverse Traversal)
# Pattern: Find the rightmost valid position and take the prefix.
# Time Complexity: \(O(n)\)
# Space Complexity: \(O(n)\) 