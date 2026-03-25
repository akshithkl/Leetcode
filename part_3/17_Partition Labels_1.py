class Solution:
    def partitionLabels(self, s: str):
        # last_index = {ch: i for i, ch in enumerate(s)}

        last_index = {}   
        for i, ch in enumerate(s):  
            last_index[ch] = i     

        partitions = []
        start = end = 0
        
        # Step 2: Iterate and mark partitions
        for i, ch in enumerate(s):
            end = max(end, last_index[ch])  # expand partition end
            if i == end:  # time to cut
                partitions.append(end - start + 1)
                start = i + 1
        
        return partitions

s = "ababcbacadefegdehijhklij"
sol = Solution()
print(sol.partitionLabels(s))  # Output: [9, 7, 8]

# | **Item**             | **Detail**                                                                            |
# | -------------------- | ------------------------------------------------------------------------------------- |
# | **Approach**         | Greedy + Hash Map                                                                     |
# | **Algorithm Type**   | Greedy                                                                                |
# | **Data Structure**   | Dictionary + List                                                                     |
# | **Time Complexity**  | O(n)                                                                                  |
# | **Space Complexity** | O(1) *(26 letters → constant)*                                                        |
