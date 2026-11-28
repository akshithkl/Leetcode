def groupAnagrams(strs):
    d = {}   # normal dictionary

    for s in strs:
        # frequency array for 26 letters
        count = [0] * 26

        # count characters
        for c in s:
            index = ord(c) - ord('a')
            count[index] += 1

        # list cannot be dict key → convert to tuple
        key = tuple(count)

        # manual dictionary handling
        if key not in d:
            d[key] = []

        d[key].append(s)

    # collect result
    result = []
    for key in d:
        result.append(d[key])

    return result


# Example
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(groupAnagrams(strs))