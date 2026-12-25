class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        max_unit = 0

        boxTypes.sort(key = lambda x:x[1],reverse = True)

        for box in boxTypes:
            if box[0] <= truckSize:
                max_unit += box[0] * box[1]
                truckSize -= box[0]

            else:
                return max_unit + truckSize * box[1]

        return max_unit