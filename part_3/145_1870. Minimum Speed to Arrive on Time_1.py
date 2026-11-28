
class Solution:
    def minSpeedOnTime(self, dist, hour):

        n = len(dist)

        if hour <= n - 1:
            return -1

        left = 1
        right = 10**7

        ans = -1

        while left <= right:

            speed = (left + right) // 2

            total_time = 0

            # First n-1 trains
            for i in range(n - 1):

                time = (dist[i] + speed - 1) // speed

                total_time += time

            # Last train: no waiting
            total_time += dist[-1] / speed

            if total_time <= hour:

                ans = speed
                right = speed - 1

            else:

                left = speed + 1

        return ans


dist = [1, 3, 2]
hour = 2.7
s = Solution()
print(s.minSpeedOnTime(dist, hour))

# | Aspect               | Value                            |
# | -------------------- | -------------------------------- |
# | **Problem Type**     | Binary Search on Answer          |
# | **Array Type**       | Sequential distances             |
# | **Algorithm**        | Binary Search                    |
# | **Approach**         | Search minimum valid speed       |
# | **Technique**        | Monotonic condition + simulation |
# | **Time Complexity**  | **O(n log M)**                   |
# | **Space Complexity** | **O(1)**                         |
