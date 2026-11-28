class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        d = {}
        for a in arrivalTime:
            for L in lights:
                r = a % period
                if r >= L:
                    if a in d and d[a] != 0:
                        if d[a] < r:
                            d[a] = period - r
                    elif a not in d:
                        d[a] = period - r
                
                else:
                    d[a] = 0

        maxVal = max(d.values())
        return maxVal

period = 3
lights = [2,1]
arrivalTime = [100,66]

print(Solution().minPenalty(period, lights, arrivalTime))