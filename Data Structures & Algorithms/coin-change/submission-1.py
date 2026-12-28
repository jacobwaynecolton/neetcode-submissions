import math
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
       # DP like the knapsack problem
       # choosing to add the denomination or not to add it, comparing it to what is best (according to this questions specifications)
       # and going with the result prior to adding the coin if it is superior as a result, in that regard
       

        slots = [math.inf] * (amount + 1)
        # With these dp questions sometimes you need to manually set these 0's
        # almost like base cases in the list(s)
        slots[0] = 0


        for i in range(0,amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    # Add the usage of the coin to the total at this point in the journey to amount
                    slots[i] = min(slots[i], slots[i - coin] + 1)
        


        return slots[amount] if slots[amount] != math.inf else -1





        