class Solution:
    def leastInterval(self, tasks, n):
        freq = {}

        for task in tasks:
            freq[task] = freq.get(task, 0) + 1

        max_freq = max(freq.values())

        max_count = 0
        for count in freq.values():
            if count == max_freq:
                max_count += 1

        result = (max_freq - 1) * (n + 1) + max_count

        return max(len(tasks), result)


# tasks = ["A","C","A","B","D","B"]
# n = 1
tasks = ["A","A","A","B","B","B"]
n = 2

# tasks = ["A", "B"]
# n = 4
print(Solution().leastInterval(tasks, n))

