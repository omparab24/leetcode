class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n = len(points)

        points.sort()
        res = n
        prev = points[0]

        for i in range(1,n):
            curr = points[i]

            if curr[0] <= prev[1]:
                res -= 1
                prev = [curr[0],min(curr[1],prev[1])]

            else:
                prev = curr

        return res
                 
        