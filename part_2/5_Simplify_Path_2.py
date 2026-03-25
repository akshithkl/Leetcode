class Solution:
    def simplifyPath(self, path):
        stack = []
        cur = ""

        for c in path:
            if c == "/":
                if cur == "..":
                    if stack:
                        stack.pop()
                elif cur != "" and cur != ".":
                    stack.append(cur)
                cur = ""
            else:
                cur += c

        # ⭐ IMPORTANT: process last part
        if cur == "..":
            if stack:
                stack.pop()
        elif cur != "" and cur != ".":
            stack.append(cur)

        return "/".join(stack)


# -------------------
# Test
# -------------------
path = "/home/user/Documents/../Pictures"
print(Solution().simplifyPath(path))