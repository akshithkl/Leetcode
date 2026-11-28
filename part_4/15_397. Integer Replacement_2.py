def integerReplacement(n: int) -> int:
    steps = 0

    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            if n == 3 or n % 4 == 1:
                n -= 1
            else:
                n += 1
        steps += 1

    return steps

n = 1234
print(integerReplacement(n))


# | Aspect               | Value                                              |
# | -------------------- | -------------------------------------------------- |
# | Problem Type         | Greedy + Bit Manipulation                          |
# | Array Type           | Not applicable (Integer problem)                   |
# | Algorithm            | Greedy Algorithm                                   |
# | Approach             | Reduce number by making optimal local choice       |
# | Technique            | Bit-based decision (n % 4 rule, trailing zeros)    |
# | Time Complexity      | O(log n)                                          |
# | Space Complexity     | O(1)                                              |