class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        max_len = 0
        zero = -1
        start = 0

        for i in range(0,n):
            if nums[i] == 0:
                start = zero + 1
                zero = i

            max_len = max(max_len,i-start)

        return max_len