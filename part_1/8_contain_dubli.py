nums = [1, 2, 3, 4, 1]
seen = set()
for num in nums:
    if num in seen:
        print(True)
        break  
    seen.add(num)
else:
   
    print(False)


# for item in sequence:
#     # loop body
# else:
#     # for-loop else



# another way to check for duplicates in a list is to compare the length of th
# list with the length of a set created from the list. A set automatically removes duplicates,
#  so if the lengths are different, it means there were duplicates in the original list.
nums = [1, 2, 3, 4, 1]

if len(nums) != len(set(nums)):
    print(True)
else:
    print(False)