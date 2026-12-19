class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Working inwards from the oceans (uphill)

        # Then the 2 sets (reachable from pacific and reachable from atlantic) will be intersected

        # First creating the reachable from the atlantic set
        reachable_from_atl = set()
        reachable_from_pac = set()

        def dfs(i,j,seen,prev_value):
            if i < 0 or j < 0 or i > len(heights) - 1 or j > len(heights[0]) - 1: 
                return
            if (i,j) in seen or prev_value > heights[i][j]:
                return
            
            seen.add((i,j))
            left = dfs(i,j-1,seen,heights[i][j])
            right = dfs(i,j+1,seen,heights[i][j])
            top = dfs(i-1,j,seen,heights[i][j])
            bottom = dfs(i+1,j,seen,heights[i][j])
            return

        
        # For top and bottom rows
        for i in range(len(heights[0])):
            dfs(0,i,reachable_from_pac,-1)
            dfs(len(heights)-1,i,reachable_from_atl,-1)

        # for left and right entries excluding the very top and bottom entries
        for j in range(len(heights)):
            dfs(j,0,reachable_from_pac,-1)
            dfs(j,len(heights[0])-1,reachable_from_atl,-1)
        return [[x[0],x[1]] for x in reachable_from_atl & reachable_from_pac]

            


        
        