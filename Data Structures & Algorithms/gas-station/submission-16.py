class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        i = 0
        while i  < len(gas) :
            dif = gas[i] - cost[i]
            j = i
            while dif >= 0:
                j += 1
                if j == len(gas):
                    j = 0
                if j == i:
                    return j
                new_dif = gas[j] - cost[j]
                dif  += new_dif
            if j > i : 
                i = j
            else:
                i += 1

        return -1