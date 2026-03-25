from collections import defaultdict
class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups = defaultdict(int)
        
        # Step 1: Group numbers by digit sum
        for i in range(1, n + 1):
            digit_sum = sum(int(d) for d in str(i))
            groups[digit_sum] += 1
        
        # Step 2: Find max group size
        max_size = max(groups.values())
        
        # Step 3: Count how many groups have this size
        return sum(1 for size in groups.values() if size == max_size)

n = 13
print(Solution().countLargestGroup(n))  

# Approach/Technique: HashMap for Grouping
# Time Complexity: O(n * d) where d is the number of digits in n (at most 4 for n <= 10^4)
# Space Complexity: O(k) where k is the number of unique digit sums (at most 36 for n <= 10^4)
# Note: Using defaultdict for cleaner code
# Note: Summing digits using sum(int(d) for d in str(i)) for clarity
# Note: Counting groups with max size using a generator expression for conciseness