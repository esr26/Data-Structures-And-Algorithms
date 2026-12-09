from collections import deque


class Solution:
    def shortestPath(self, grid: list[list[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])

        if k >= m + n - 2:
            return m + n - 2

        queue = deque([(0, 0, k, 0)])

        visited = [[-1] * n for _ in range(m)]
        visited[0][0] = k

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            r, c, rem, steps = queue.popleft()

            if r == m - 1 and c == n - 1:
                return steps

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    new_rem = rem - grid[nr][nc]

                    if new_rem < 0:
                        continue
                    if new_rem <= visited[nr][nc]:
                        continue

                    visited[nr][nc] = new_rem
                    queue.append((nr, nc, new_rem, steps + 1))

        return -1
