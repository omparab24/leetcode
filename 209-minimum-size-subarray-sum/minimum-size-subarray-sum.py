class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_length = float('inf')
        n = len(nums)
        total = 0
        l = 0 
        
        for r in range(0,n):
            total += nums[r]

            while total >= target:
                min_length = min(min_length,r-l+1)
                total -= nums[l]
                l += 1

        return min_length if min_length < float('inf') else 0