class Solution:
    def findNumberOfLIS(self, nums):
        n = len(nums)
        memo = {}

        def dfs(i):
            if i in memo:
                return memo[i]
            
            max_len = 1      # at least the element itself
            total_count = 1  # at least one subsequence
            
            for j in range(i + 1, n):
                if nums[j] > nums[i]:
                    length_j, count_j = dfs(j)
                    
                    # Found longer subsequence
                    if 1 + length_j > max_len:
                        max_len = 1 + length_j
                        total_count = count_j
                    
                    # Found another same-length subsequence
                    elif 1 + length_j == max_len:
                        total_count += count_j
            
            memo[i] = (max_len, total_count)
            return memo[i]

        max_length = 0
        result = 0

        for i in range(n):
            length_i, count_i = dfs(i)
            
            if length_i > max_length:
                max_length = length_i
                result = count_i
            elif length_i == max_length:
                result += count_i

        return result
    
nums = [1,3,5,4,7]
s = Solution()
print(s.findNumberOfLIS(nums))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Dynamic Programming (Subsequence DP)       |
# | **Array Type**       | Unsorted Integer Array                     |
# | **Algorithm**        | Longest Increasing Subsequence Variant     |
# | **Approach**         | DP (Top-Down with Memoization / Bottom-Up) |
# | **Technique**        | State Tracking (Length + Count Tracking)   |
# | **Time Complexity**  | O(n²)                                      |
# | **Space Complexity** | O(n)                                       |