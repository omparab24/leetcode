class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        max_time = 0
        max_heap = []

        courses.sort(key = lambda x:x[1])

        for duration,end_time in courses:
            max_time += duration 
            heapq.heappush(max_heap,-duration)

            if max_time > end_time:
                max_time += heapq.heappop(max_heap)

        return len(max_heap)