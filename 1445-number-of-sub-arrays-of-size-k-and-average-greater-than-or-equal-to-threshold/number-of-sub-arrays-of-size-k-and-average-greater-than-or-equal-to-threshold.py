
class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        n = len(arr)
        curr_sum = 0
        count = 0

        # First window
        for i in range(k):
            curr_sum += arr[i]

        if curr_sum / k >= threshold:
            count += 1

        # Sliding window
        for i in range(k, n):
            curr_sum += arr[i]
            curr_sum -= arr[i-k]

            avg = curr_sum / k

            if avg >= threshold:
                count += 1

        return count
