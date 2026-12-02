class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        res = 0

        for num in nums:
            res = res ^ num

        diff = res & -res

        a =0 
        b =0 

        for num in nums:
            if num & diff:
                a = a ^ num

            else:
                b = b ^ num

        return [a,b]
