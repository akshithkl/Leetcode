
class Solution:
    def totalFruit(self, fruits):
        from collections import defaultdict
        
        count = defaultdict(int)
        left = 0
        max_len = 0
        
        for right in range(len(fruits)):
            count[fruits[right]] += 1
            
            # If we have more than 2 types, shrink window
            while len(count) > 2:
                count[fruits[left]] -= 1
                if count[fruits[left]] == 0:
                    del count[fruits[left]]
                left += 1
            
            # Update max window size
            max_len = max(max_len, right - left + 1)
        
        return max_len

fruits = [1,2,1,1,3,4,2,2,2,2,4]
solution = Solution()
print(solution.totalFruit(fruits))  # Output: 4

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Sliding Window                                   |
# | **Technique**           | Two Pointers                                     |
# | **Data Structure Used** | Hash Map                                         |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(1) (at most 3 types of fruits in the map)    |

# Sliding window to find longest subarray with at most 2 distinct elements

