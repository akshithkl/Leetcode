class Iterator:
    def __init__(self, nums):
        self.nums = nums
        self.index = 0

    def next(self):
        value = self.nums[self.index]
        self.index += 1
        return value

    def hasNext(self):
        return self.index < len(self.nums)


class PeekingIterator:
    def __init__(self, iterator):
        self.iterator = iterator

        # Store the first element
        self.next_element = iterator.next()

    def peek(self):
        # Return next element WITHOUT moving
        return self.next_element

    def next(self):
        # Save current element
        current = self.next_element

        # Move to the next element
        if self.iterator.hasNext():
            self.next_element = self.iterator.next()
        else:
            self.next_element = None

        return current

    def hasNext(self):
        return self.next_element is not None


# -------------------------
# Test
# -------------------------

nums = [1, 2, 3]

iterator = Iterator(nums)
peekingIterator = PeekingIterator(iterator)

print(peekingIterator.next())      # 1
print(peekingIterator.peek())      # 2
print(peekingIterator.next())      # 2
print(peekingIterator.next())      # 3
print(peekingIterator.hasNext())   # False