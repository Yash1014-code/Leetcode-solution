class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)  
        s = 0  
        i_count = float("inf")
        ind = 0
        for i in range(n):
            s += nums[i]
            total -= nums[i]
            if i == n - 1:
                i_avg = s // (i + 1)
            else:
                i_avg = abs((s // (i + 1)) - (total // (n - i - 1)))
            if i_avg < i_count:
                i_count = min(i_count, i_avg)
                ind = i
        return ind        

