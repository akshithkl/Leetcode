from collections import Counter

class Solution:
    def leastInterval(self, tasks, n):
        freq = Counter(tasks)
        cooldown = {}   # task -> next available time
        time = 0

        while freq:

            for task in list(freq.keys()):
                if task not in cooldown or cooldown[task] <= time:
                    # execute task
                    freq[task] -= 1
                    if freq[task] == 0:
                        del freq[task]

                    cooldown[task] = time + n + 1
                    break # execute only one task per unit

            time += 1

        return time
    
tasks = ["A","A","A","B","B","B"]
n = 2
print(Solution().leastInterval(tasks, n))

# Brute Force Approach: Check each time unit and execute a task if available, otherwise idle. Use a frequency counter to track remaining tasks and a cooldown dictionary to track when tasks can be executed again.

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |  
# | **Algorithm**         | Greedy Algorithm with Frequency Counting and Cooldown Management     |
# | **Approach**          | Task Scheduling with Cooldown Management                                      |
# | **Technique**         | Counter for Frequency Counting, Dictionary for Cooldown Tracking |
# | **Time Complexity**   | `O(T * N)` (where T is the number of unique tasks and N is the cooldown period)                  |
# | **Space Complexity**  | `O(T)` (for the frequency counter and cooldown dictionary)                        | 