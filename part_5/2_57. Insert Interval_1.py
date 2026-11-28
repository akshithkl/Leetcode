class Solution:
    def insert(self, intervals, newInterval):

        res = []
        i = 0
        n = len(intervals)

        # Step 1: Add intervals before newInterval
        #  why loop because if in case intervals[i][1] < newInterval[0] then till doesnt comes 
        # under then append happens because only newinterval is there so that we confirm first
        # loop gives currect
        
        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        # Step 2: Merge overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:

            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])

            i += 1

        # Add merged interval
        res.append(newInterval)

        # Step 3: Add remaining intervals
        while i < n:
            res.append(intervals[i])
            i += 1

        return res


intervals = [[1, 3], [6, 9]]
newInterval = [2, 5]
print(Solution().insert(intervals, newInterval))