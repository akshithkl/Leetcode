class Solution:
    def completePrime(self, num: int) -> bool:
        def is_prime(n):
            if n <= 1:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True

        s = str(num)

        for i in range(1, len(s) + 1):
            prefix = int(s[:i])
            suffix = int(s[len(s) - i:])

            if not is_prime(prefix) or not is_prime(suffix):
                return False

        return True

# Example Usage
num = 1
print(Solution().completePrime(num))
