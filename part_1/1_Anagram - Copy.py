import collections

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
d = {}

for s in strs:
    count = [0] * 26

    for letter in s:
        count[ord(letter) - ord('a')] += 1

    if tuple(count) not in d:
        d[tuple(count)] = []
    d[tuple(count)].append(s)

print(list(d.values()))
print(d.values())

print(d)

res = []
for v in d.values():
    res.append(v)
print(res)