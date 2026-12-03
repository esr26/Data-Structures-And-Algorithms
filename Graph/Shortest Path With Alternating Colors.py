from collections import defaultdict, deque


class Solution:
    def shortestAlternatingPaths(
        self,
        n: int,
        redEdges: list[list[int]],
        blueEdges: list[list[int]],
    ) -> list[int]:
        graph = defaultdict(list)

        for u, v in redEdges:
            graph[u].append((v, "R"))

        for u, v in blueEdges:
            graph[u].append((v, "B"))

        ans = [-1] * n
        ans[0] = 0

        queue = deque([(0, None, 0)])
        visited = {(0, None)}

        while queue:
            node, last_color, dist = queue.popleft()

            for nei, color in graph[node]:
                if color == last_color:
                    continue

                state = (nei, color)
                if state in visited:
                    continue

                visited.add(state)
                queue.append((nei, color, dist + 1))

                if ans[nei] == -1:
                    ans[nei] = dist + 1

        return ans
