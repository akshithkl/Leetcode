class Solution:
    def jump(self, nums):
        total_jumps = 0

        # destination is last index
        destination = len(nums) - 1

        coverage = 0
        last_jump_idx = 0

        # Base case
        if len(nums) == 1:
            return 0

        # Greedy strategy: extend coverage as long as possible
        for i in range(len(nums)):
            coverage = max(coverage, i + nums[i])

            if i == last_jump_idx:
                last_jump_idx = coverage
                total_jumps += 1

                # check if we reached destination already
                if coverage >= destination:
                    return total_jumps

        return total_jumps

nums = [2,3,1,1,4]
print(Solution().jump(nums))  