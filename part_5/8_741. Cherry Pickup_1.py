from collections import deque

class Solution:
    def cherryPickup(self, grid):
        n = len(grid)

        if grid[0][0] == -1 or grid[n-1][n-1] == -1:
            return 0

        q = deque()

        # (r1, r2, cherries)
        q.append((0, 0, grid[0][0]))

        steps = 0

        while steps < 2 * n - 2:

            size = len(q)
            next_best = {}

            for _ in range(size):

                state = q.popleft()

                r1 = state[0]
                r2 = state[1]
                cherries = state[2]

                c1 = steps - r1
                c2 = steps - r2

                # Person 1: Down or Right
                # Person 2: Down or Right

                for move1 in range(2):
                    for move2 in range(2):

                        nr1 = r1 + move1
                        nr2 = r2 + move2

                        nc1 = steps + 1 - nr1
                        nc2 = steps + 1 - nr2

                        if nr1 >= n or nr2 >= n:
                            continue

                        if nc1 < 0 or nc2 < 0:
                            continue

                        if grid[nr1][nc1] == -1:
                            continue

                        if grid[nr2][nc2] == -1:
                            continue

                        new_cherries = cherries

                        new_cherries += grid[nr1][nc1]

                        if nr1 != nr2 or nc1 != nc2:
                            new_cherries += grid[nr2][nc2]

                        new_state = (nr1, nr2)

                        if new_state not in next_best:
                            next_best[new_state] = new_cherries

                        elif new_cherries > next_best[new_state]:
                            next_best[new_state] = new_cherries

            # Add next level states to queue
            for state in next_best:

                q.append((
                    state[0],
                    state[1],
                    next_best[state]
                ))

            steps += 1

        # Destination
        answer = 0

        while q:
            state = q.popleft()

            if state[0] == n-1 and state[1] == n-1:
                if state[2] > answer:
                    answer = state[2]

        return answer

grid = [[0, 1, -1], [1, 0, -1], [1, 1, 1]]
print(Solution().cherryPickup(grid))