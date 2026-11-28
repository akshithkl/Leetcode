
def is_subsequence(s, target):
    i = 0

    for ch in target:
        if i < len(s) and s[i] == ch:
            i += 1

    return i == len(s)


def brute_scs(str1, str2):

    from itertools import product

    chars = list(set(str1 + str2))

    for length in range(max(len(str1), len(str2)), len(str1) + len(str2) + 1):

        for candidate in product(chars, repeat=length):

            s = "".join(candidate)

            if is_subsequence(str1, s) and is_subsequence(str2, s):
                return s


str1 = "abac"
str2 = "cab"
print(is_subsequence(str1, str2))

# Time : O((m+n)\cdot k^{m+n})
# space : O(m+n)