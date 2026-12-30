class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: list[list[int]]) -> int:
        max_distance = startFuel
        max_heap = []
        stops = 0
        i = 0
        n = len(stations)

        while max_distance < target:

            if i < n and stations[i][0] <= max_distance:
                heapq.heappush(max_heap,-stations[i][1])
                i += 1

            else:
                if not max_heap:
                    return -1

                max_distance += -heapq.heappop(max_heap)
                stops += 1

        return stops

        