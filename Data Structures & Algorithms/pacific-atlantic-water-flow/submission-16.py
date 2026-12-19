class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Working inwards from the oceans (uphill)

        # Then the 2 sets (reachable from pacific and reachable from atlantic) will be intersected

        # First creating the reachable from the atlantic set
        reachable_from_atl = set()
        reachable_from_pac = set()

        def dfs(i,j,seen,prev_value,source):
            print(f"{i} {j}, prev = {prev_value}")
            if i < 0 or j < 0 or i > len(heights) - 1 or j > len(heights[0]) - 1: 
                print('bounds')
                return
            if (i,j) in seen or prev_value > heights[i][j]:
                print('seen or height')
                return
            if source == 'atl':
                reachable_from_atl.add((i,j))
            else:
                reachable_from_pac.add((i,j))
            left = dfs(i,j-1,seen,heights[i][j],source)
            right = dfs(i,j+1,seen,heights[i][j],source)
            top = dfs(i-1,j,seen,heights[i][j],source)
            bottom = dfs(i+1,j,seen,heights[i][j],source)
            return

        
        # For top and bottom rows
        for i in range(len(heights[0])):
            dfs(0,i,reachable_from_pac,-1,'pac')
            dfs(len(heights)-1,i,reachable_from_atl,-1,'atl')

        # for left and right entries excluding the very top and bottom entries
        for j in range(len(heights)):
            dfs(j,0,reachable_from_pac,-1,'pac')
            dfs(j,len(heights[0])-1,reachable_from_atl,-1,'atl')
        print(reachable_from_atl)
        print(reachable_from_pac)
        return [[x[0],x[1]] for x in reachable_from_atl & reachable_from_pac]

            


        
        