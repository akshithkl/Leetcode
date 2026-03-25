class Solution:
    def partitionLabels(self, s: str):
        partitions = []
        start = 0
        
        while start < len(s):
            end = start
            seen = set(s[start])  # characters in current partition
            i = start + 1
            
            # expand until all characters are unique to this part
            while i < len(s):
                seen.add(s[i])
                # check if any seen char still appears later
                remaining = s[i+1:]
                if any(ch in remaining for ch in seen):
                    i += 1
                else:
                    break
            
            # cut partition here
            partitions.append(i - start + 1)
            start = i + 1
        
        return partitions

s = "ababcbacadefegdehijhklij"
sol = Solution()
print(sol.partitionLabels(s))  # Output: [9, 7, 8]


# | **Item**             | **Brute Force**                                 | **Optimized (Greedy)**      |
# | -------------------- | ----------------------------------------------- | --------------------------- |
# | **Approach**         | Check each substring until no overlap           | Use last index of each char |
# | **Algorithm Type**   | Exhaustive search                               | Greedy                      |
# | **Data Structure**   | Set + String slicing                            | Dictionary + List           |
# | **Time Complexity**  | **O(n²)** (because of repeated substring scans) | **O(n)**                    |
# | **Space Complexity** | **O(n)** (temporary sets/strings)               | **O(1)** *(26 letters)*     |
