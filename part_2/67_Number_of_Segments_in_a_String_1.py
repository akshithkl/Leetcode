class Solution:
    def countSegments(self, s: str) -> int:
        count = 0
        in_segment = False

        for ch in s:
            if ch != ' ':
                if not in_segment:
                    count += 1
                    in_segment = True
            else:
                in_segment = False

        return count


s = "Hello, my name is John"
print(Solution().countSegments(s))


# Category	Classification
# Main pattern	String Traversal
# Technique	State Tracking
# Approach	Single Pass
# Algorithm	Finite State Machine (FSM)
# Time Complexity	O(n)
# Space Complexity	O(1)