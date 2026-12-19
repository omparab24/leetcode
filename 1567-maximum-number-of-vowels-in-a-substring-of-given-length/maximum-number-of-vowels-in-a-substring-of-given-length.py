class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        curr_vow = 0
        max_vow = 0

        for i in range(0,k):
            if s[i] in 'aeiou':
                curr_vow += 1

        max_vow = curr_vow

        for i in range(k,n):
            if s[i] in 'aeiou':
                curr_vow += 1

            if s[i-k] in 'aeiou':
                curr_vow -= 1
            
            max_vow = max(curr_vow,max_vow)

        return max_vow
        

        


        
        