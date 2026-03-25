from itertools import combinations

class Solution:
    def combinationSum2(self, candidates, target: int):
        result = set()
        n = len(candidates)

        # Try all subset lengths (1 to n)
        for r in range(1, n + 1):
            for combo in combinations(range(n), r):
                subset = [candidates[i] for i in combo]
                if sum(subset) == target:
                    result.add(tuple(sorted(subset)))  # Add as tuple to handle uniqueness

        return [list(x) for x in result]

candidates = [10,1,2,7,6,1,5]
target = 8
print(Solution().combinationSum2(candidates, target))

# | Category                | Description                                                         |
# | ----------------------- | ------------------------------------------------------------------- |
# | **Approach**            | Generate all subsets (power set), filter by target sum, deduplicate |
# | **Technique Used**      | Subset generation, filtering, sorting, deduplication using `set`    |
# | **Algorithm Type**      | Exhaustive Search (Brute-force)                                     |
# | **Sorting Used**        | Yes (to help with duplicate removal via `set`)                      |
# | **Recursion**           | ❌ Not used (uses combinations from `itertools`)                     |
# | **Duplicates Handling** | Done via sorting + storing in a `set` of tuples                     |
# | **Time Complexity**     | `O(n × 2ⁿ)` – Generating subsets × Sum check                        |
# | **Space Complexity**    | `O(2ⁿ × n)` – To store all possible subsets and final results       |
# | **Optimizations**       | ❌ None – No pruning, no early stopping                              |
