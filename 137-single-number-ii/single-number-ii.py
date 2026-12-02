class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        ones = 0
        two = 0

        for num in nums:
            ones = (ones ^ num) & ~(two)
            two = (two ^ num) & ~(ones)

        return ones
        