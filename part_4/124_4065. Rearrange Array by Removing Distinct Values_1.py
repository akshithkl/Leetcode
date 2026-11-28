from collections import Counter
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        hash = Counter(nums)
        hash = dict(sorted(hash.items()))
        res = []

        while len(res) < len(nums):
            for key in hash:
                if hash[key] > 0:
                    res.append(key)
                    hash[key] -= 1

        return res


nums = [3,1,3,2,1,3]
print(Solution().rearrangeArray(nums))
        
        