import heapq
def reorganizeString(s):
    freq ={}
    for c in s:
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1

    max_heap = []
    for k, v in freq.items():
        max_heap.append((-v, k))
    
    heapq.heapify(max_heap)

    res = []
    prv_c = ''
    prv_v = 0

    while max_heap:
        v, c = heapq.heappop(max_heap)
        res.append(c)

        if prv_v < 0:
            heapq.heappush(max_heap,(prv_v, prv_c))
        prv_c = c
        prv_v = v + 1

    return "".join(res)     

s = "xxxrwppk"
# s = "xxxxxppk"

print(reorganizeString(s))