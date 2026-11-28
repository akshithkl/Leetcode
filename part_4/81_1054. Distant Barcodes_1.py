import heapq

class Solution:
    def rearrangeBarcodes(self, barcodes):
        hashmap = {}
        for b in barcodes:
            if b not in hashmap:
                hashmap[b] = 1
            else:
                hashmap[b] += 1
        
        hq = []
        
        for k, v in hashmap.items():
            heapq.heappush(hq, (-v,k))
        
        res = []
        prevVal = 0
        prevKey = 0
        while hq:
            val , key = heapq.heappop(hq)
            res.append(key)

            if prevVal < 0:
                heapq.heappush(hq, (prevVal, prevKey))
            
            prevVal = val + 1
            prevKey = key
        
        return res

barcodes = [1,1,1,1,2,2,3,3]

sol = Solution()
print(sol.rearrangeBarcodes(barcodes))     
                


#  | Aspect               | Value                                                                               |
# | -------------------- | -------------------------------------------------------------------------------------|
# | **Problem Type**     | Greedy                                                                                |
# | **Array Type**       | Frequency (Hash Map)                                                            |
# | **Algorithm**        | Max Heap (Priority Queue)                                                                    |
# | **Approach**         | Always choose the barcode with the highest remaining frequency that is different from the
# previously placed barcode. |
# | **Technique**        | Greedy + Max Heap + Hold Previous Element                                                      |
# | **Time Complexity**  | **O(n log k)**                                                                      |
# | **Space Complexity** | **O(k)**                                                                            |

       

                