def removeDuplicates(s: str) -> str:
    arr = list(s)
    while True:
        i = 0
        removed = False
        while i < len(arr) - 1:
            if arr[i] == arr[i + 1]:
                # remove two elements at indices i and i+1
                arr.pop(i)     # cost O(n)
                arr.pop(i)     # cost O(n)
                removed = True
                break
            else:
                i += 1
        if not removed:
            break
    return ''.join(arr)

s = "abbaca"
print(removeDuplicates(s))


# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Brute Force                                      |
# | **Technique**           | Iterative Removal of Adjacent Duplicates        |
# | **Data Structure Used** | List                                             |
# | **Time Complexity**     |  O(n^2)                                          |
# | **Space Complexity**    |  O(n)                                            |

# Brute force with repeated scans and removals
