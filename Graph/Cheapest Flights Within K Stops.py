from collections import defaultdict
import heapq


class Solution:
    def findCheapestPrice(
        self,
        n: int,
        flights: list[list[int]],
        src: int,
        dst: int,
        k: int,
    ) -> int:
        graph = defaultdict(list)

        for u, v, price in flights:
            graph[u].append((v, price))

        inf = float("inf")
        dist = [inf] * n
        dist[src] = 0
        min_heap = [(0, 0, src)]

        while min_heap:
            flights_used, cost, city = heapq.heappop(min_heap)

            if flights_used > k:
                continue

            for nei, price in graph[city]:
                new_cost = cost + price

                if new_cost < dist[nei]:
                    dist[nei] = new_cost
                    heapq.heappush(min_heap, (flights_used + 1, new_cost, nei))

        return dist[dst] if dist[dst] != inf else -1
