class Solution:
    def accountsMerge(self, accounts):
        parent = {}
        owner = {}

        # Find with path compression
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        # Union two emails
        def union(a, b):
            parent[find(a)] = find(b)

        # 1️⃣ Initialize parent for every email and map email → name
        for acc in accounts:
            name = acc[0]
            first_email = acc[1]

            for email in acc[1:]:
                if email not in parent:
                    parent[email] = email
                owner[email] = name
                union(first_email, email)

        # 2️⃣ Group emails by their root parent
        groups = {}
        for email in parent:
            root = find(email)
            if root not in groups:
                groups[root] = []
            groups[root].append(email)

        # 3️⃣ Build final result (sort emails inside each group)
        result = []
        for root in groups:
            result.append([owner[root]] + sorted(groups[root]))

        return result

accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],
            ["John","johnsmith@mail.com","john00@mail.com"],
            ["Mary","mary@mail.com"],
            ["John","johnnybravo@mail.com"]]

print(Solution().accountsMerge(accounts))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Union-Find (Disjoint Set Union)                                          |
# | **Approach**          | Grouping by Connected Components                                         |
# | **Technique**         | Path Compression and Union by Rank                                      |
# Time: O(N · K · log K)
# because sorting dominates.

# Space: O(N · K)
# because storing all emails.