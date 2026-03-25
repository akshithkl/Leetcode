def removeDuplicates(s: str) -> str:
    arr = list(s)
    n = len(arr)

    # Outer for loop acts like "while changed"
    for _ in range(n):  # at most n passes needed
        removed = False
        i = 0

        # Inner for loop scans the list
        for j in range(len(arr) - 1):
            if i < len(arr) - 1 and arr[i] == arr[i + 1]:
                arr.pop(i)
                arr.pop(i)
                removed = True
                break  # restart after removal
            else:
                i += 1

        if not removed:
            break  # no more duplicates, exit early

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