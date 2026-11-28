class Solution:
    def minAbsoluteDifference(self, nums: list[int]) -> int:
        minDist = float("inf")

        for i in range(len(nums)-1):
            for j in range(i+1, len(nums)):

                if (nums[i] == 1 and nums[j] == 2) or (nums[i] == 2 and nums[j] == 1):
                    lenght = abs(i-j)
                    minDist =  min( minDist, lenght)

        if minDist == float("inf"): 
            return -1

        else:
            return minDist
                
nums = [1,0,0,2,0,1]
s = Solution()
print(s.minAbsoluteDifference(nums))