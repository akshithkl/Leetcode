class Solution:
    def accountsMerge(self, accounts):
        parent = {}
        rank = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])  
            return parent[x]

        def union(x, y):
            rootX, rootY = find(x), find(y)
            if rootX != rootY:
                if rank[rootX] < rank[rootY]:
                    parent[rootX] = rootY
                elif rank[rootX] > rank[rootY]:
                    parent[rootY] = rootX
                else:
                    parent[rootY] = rootX
                    rank[rootX] += 1

        email_to_name = {}

        # Step 1: initialize DSU parents
        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                    rank[email] = 0
                email_to_name[email] = name
                union(first_email, email)

        # Step 2: group emails by root
        groups = {}
        for email in parent:
            root = find(email)
            groups.setdefault(root, []).append(email)

        # Step 3: prepare output
        result = []
        for root_email, emails in groups.items():
            result.append([email_to_name[root_email]] + sorted(emails))

        return result


accounts = [["John","johnsmith@mail.com","john_newyork@mail.com"],
            ["John","johnsmith@mail.com","john00@mail.com"],
            ["Mary","mary@mail.com"],
            ["John","johnnybravo@mail.com"]]

print(Solution().accountsMerge(accounts))


# | **Aspect**                     | **Value**                                                                                                                                                                                              |
# | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
# | **Algorithm Used**             | Disjoint Set Union (Union–Find)                                                                                                                                                                        |
# | **Key Idea**                   | Treat each email as a node. If two emails appear in the same account → union them. Finally group by root parent.                                                                                       |
# | **DSU Optimizations**          | Path Compression + Union by Rank                                                                                                                                                                       |
# | **Time Complexity**            | **O(N · K · α(NK))** where: <br>• N = number of accounts <br>• K = average emails per account <br>• α = inverse Ackermann (≈ constant) <br>Sorting final lists → **O(M log M)** where M = total emails |
# | **Simplified Time Complexity** | **O(N · K · log K)** (common LeetCode explanation)                                                                                                                                                     |
# | **Space Complexity**           | **O(M)** for parent map, rank map, email → name map                                                                                                                                                    |
# | **Data Structures Used**       | HashMaps, DSU, List                                                                                                                                                                                    |
# | **Why DSU Works**              | Merges email groups even if accounts appear in different rows but share emails                                                                                                                         |
# | **Final Step**                 | Group emails by root, sort them, attach user name                                                                                                                                                      |
