class Solution:
    
    def removeKdigits(self, num: str, k: int) -> str:

        # Base case
        if k == 0:

            # Remove leading zeros manually
            i = 0

            while i < len(num) and num[i] == '0':
                i += 1

            temp = ""

            while i < len(num):
                temp += num[i]
                i += 1

            if temp == "":
                return "0"

            return temp

        smallest = None

        # Try removing each digit one by one
        for i in range(len(num)):

            # Remove digit at index i
            new_num = num[:i] + num[i+1:]

            # Recursive call
            result = self.removeKdigits(new_num, k - 1)

            # Update smallest
            if smallest is None or int(result) < int(smallest):
                smallest = result

        return smallest
    
# num = "1432219"
# k = 3 
num = "10200"
k = 1
s = Solution()
print(s.removeKdigits(num, k))

# | Aspect               | Value                                                      |
# | -------------------- | ---------------------------------------------------------- |
# | **Problem Type**     | Recursive Backtracking Problem                                |
# | **Array Type**       | N/A                                                        |
# | **Algorithm**        | Recursive Backtracking                                             |
# | **Approach**         | Try removing each digit and recursively solve for remaining digits |
# | **Technique**        | Brute Force Recursive Solution                                 |
# | **Time Complexity**  | O(n^k)                                                       |
# | **Space Complexity** | O(n) (due to recursion stack)                                                       |    