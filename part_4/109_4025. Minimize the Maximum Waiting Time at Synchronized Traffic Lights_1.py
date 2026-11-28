class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        max_light = max(lights)
        ans = 0

        for t in arrivalTime:
            r = t % period

            if r < max_light:
                wait = 0
            else:
                wait = period - r

            ans = max(ans, wait)

        return ans

period = 3
lights = [2,1]
arrivalTime = [100,66]

print(Solution().minPenalty(period, lights, arrivalTime))