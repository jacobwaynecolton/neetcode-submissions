import math
class Solution:
    def rob(self, nums: List[int]) -> int:
        
        dp = [0] * (len(nums))

        if len(nums) == 1 :
            return nums[0]


        for i in range(len(nums)):
            dp[i] = max(dp[i-2]+ nums[i], dp[i-1])
        
        return dp[len(nums) -1]