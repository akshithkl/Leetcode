from collections import defaultdict

def groupAnagrams(strs):
    groups = defaultdict(list)

    for word in strs:
        freq = {}

        # build frequency map
        for ch in word:
            freq[ch] = freq.get(ch, 0) + 1

        # dictionary cannot be key → convert to tuple
        key = tuple(sorted(freq.items()))

        groups[key].append(word)

    return list(groups.values())


strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(groupAnagrams(strs))


# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | String + Hashing Problem                   |
# | **Array Type**       | Dynamic Hash Map (Dictionary of Lists)     |
# | **Algorithm**        | Frequency Counting + Hash Grouping         |
# | **Approach**         | Build character frequency signature        |
# | **Technique**        | Hash Table / Key Normalization             |
# | **Time Complexity**  | O(n · k log k)                             |
# | **Space Complexity** | O(n · k)                                   |