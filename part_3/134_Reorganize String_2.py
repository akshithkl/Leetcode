import heapq
# from collections import Counter

def reorganizeString(s: str) -> str:
    # freq = Counter(s)
    freq ={}
    for c in s:
        if c in freq:
            freq[c] += 1
        else:
            freq[c] = 1

    # max heap using negative counts
    max_heap = []
    for char, count in freq.items():
        max_heap.append((-count, char)) 
    heapq.heapify(max_heap)

    prev_count, prev_char = 0, ''
    result = []

    while max_heap:
        count, char = heapq.heappop(max_heap)
        result.append(char)

        # push previous back if remaining
        if prev_count < 0:
            heapq.heappush(max_heap, (prev_count, prev_char))

        count += 1  # reduce frequency
        prev_count, prev_char = count, char

    res = "".join(result)
    return res if len(res) == len(s) else ""

# s = "aab"
s = "xxxrwppk"
# s = "xxxxxppk"

print(reorganizeString(s))


# | Aspect               | Value                                              |
# | -------------------- | -------------------------------------------------- |
# | **Problem Type**     | Greedy + Heap (Priority Queue)                     |
# | **Array Type**       | String (Character Frequency Problem)               |
# | **Algorithm**        | Max Heap (Priority Queue)                          |
# | **Approach**         | Place most frequent characters alternately         |
# | **Technique**        | Frequency Counting + Greedy Selection              |
# | **Time Complexity**  | O(n log k)  (k = number of unique characters)     |
# | **Space Complexity** | O(k)                                               |