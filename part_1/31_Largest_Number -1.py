def bubble_sort_desc(arr):
    n = len(nums)

    # Bubble Sort
    for i in range(n):
        for j in range(0, n - i - 1):

            # Swap if current order makes a smaller number
            if str(nums[j]) + str(nums[j + 1]) < str(nums[j + 1]) + str(nums[j]):
                nums[j], nums[j + 1] = nums[j + 1], nums[j]

    # Convert to string
    arr = [] 
    for n in nums:
        arr.append(str(n))

    ans = "".join(arr)

    # Handle cases like [0,0]
    return "0" if ans[0] == "0" else ans


nums = [3, 30, 34, 5, 9]
print(bubble_sort_desc(nums))