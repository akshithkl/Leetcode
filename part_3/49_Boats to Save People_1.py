class Solution:
    def numRescueBoats(self, people, limit):
        people.sort()
        l, r = 0, len(people) - 1
        boats = 0

        while l <= r:
            if people[l] + people[r] <= limit:
                l += 1  # pair lightest with heaviest
            r -= 1      # heaviest always goes
            boats += 1  # one boat used

        return boats

people = [3,5,3,4,1]
limit = 5
print(Solution().numRescueBoats(people, limit))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Greedy                                                                   |
# | **Approach**          | Two-Pointer Technique                                                    |
# | **Technique**         | Sorting followed by Two-Pointer Traversal                                |
# | **Time Complexity**   | `O(n log n)` (due to sorting)                                           |
# | **Space Complexity**  | `O(1)` (if sorting in place)                                            |
