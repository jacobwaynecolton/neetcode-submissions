class Solution:
    def rob(self, nums: List[int]) -> int:

        def hr1(nums,dp):  

            for i in range(len(nums)):
                print(f"hit : {dp[i-2]} {dp[i-1]} {nums[i]}")
                dp[i] = max(dp[i-2]+nums[i],dp[i-1])
            
    
            return dp[len(nums)-1]
 
        # if we do include the first number as a choice
        dp = [0] * len(nums)
        dp[0] = nums[0]
        if len(nums) == 2:
            first_ret = nums[0]
        else:
            first_ret = hr1(nums[:-1],dp)

        # if we dont include the first number
        dp2 = [0] * len(nums)
        second_ret = hr1(nums[1:],dp2)


        print(first_ret,second_ret)


        return max(first_ret,second_ret)
                
            
