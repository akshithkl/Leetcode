class Solution:
    def totalFruit(self, fruits):
        basket = {}   # normal dictionary
        left = 0
        max_len = 0

        for right in range(len(fruits)):
            fruit = fruits[right]

            # add fruit to the dictionary
            if fruit in basket:
                basket[fruit] += 1
            else:
                basket[fruit] = 1

            # shrink window if more than 2 types
            while len(basket) > 2:
                left_fruit = fruits[left]
                basket[left_fruit] -= 1
                
                if basket[left_fruit] == 0:
                    del basket[left_fruit]
                
                left += 1

            # update max
            max_len = max(max_len, right - left + 1)

        return max_len

fruits = [1,2,1,1,3,4,2,2,2,2,4]
solution = Solution()
print(solution.totalFruit(fruits))  # Output: 4

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Sliding Window                                   |
# | **Technique**           | Two Pointers                                     |
# | **Data Structure Used** | Dictionary                                       |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(1) (at most 3 types of fruits in the map)    |

# Sliding window to find longest subarray with at most 2 distinct elements

