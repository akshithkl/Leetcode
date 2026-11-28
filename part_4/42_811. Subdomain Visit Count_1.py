class Solution:
    def subdomainVisits(self, cpdomains):
        
        count_map = {}

        for item in cpdomains:

            # Split count and domain
            count, domain = item.split()
            count = int(count)

            # Split domain parts
            parts = domain.split(".")

            # Generate subdomains
            for i in range(len(parts)):

                subdomain = ".".join(parts[i:])

                # Add visits
                count_map[subdomain] = count_map.get(subdomain, 0) + count

        # Build answer
        result = []

        for domain, count in count_map.items():
            result.append(str(count) + " " + domain)

        return result
    
cpdomains = ["9001 discuss.leetcode.com"]
solution = Solution()
print(solution.subdomainVisits(cpdomains))