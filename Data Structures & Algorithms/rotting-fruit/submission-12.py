class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        # Helper function to find all of the rotten and non-rotten bananas
        def map_out(grid):
            rot = set()
            fresh = set()
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    if grid[i][j] == 1:
                        fresh.add((i,j))
                    elif grid[i][j] == 2:
                        rot.add((i,j))
            return rot,fresh
      
        # Map out the grid
        rot,fresh = map_out(grid)
        if not fresh:
            return 0
        elif not rot:
            return -1
 
        sec = 0
        # Creating a while loop to iterate through each second
        # If there is no more spreading and !empty(fresh) return -1
        while True:
            new_rot = set()
            # iterating through all of the  rotted bananas
            updated = False
            for banana in rot:
                if (banana[0] +1, banana[1]) in fresh:
                    updated = True
                    fresh.remove((banana[0]+1,banana[1]))
                    new_rot.add((banana[0]+1,banana[1]))
                if (banana[0], banana[1]+1) in fresh:
                    updated = True
                    fresh.remove((banana[0],banana[1]+1))
                    new_rot.add((banana[0],banana[1]+1))
                if (banana[0] -1, banana[1]) in fresh:
                    updated = True
                    fresh.remove((banana[0]-1,banana[1]))
                    new_rot.add((banana[0]-1,banana[1]))
                if (banana[0], banana[1]-1) in fresh:
                    updated = True
                    fresh.remove((banana[0],banana[1]-1))
                    new_rot.add((banana[0],banana[1]-1))
            if not updated:
                if fresh:
                    print(fresh)
                    print(new_rot)
                    return -1
                else:
                    return sec
                
            rot = new_rot
                
            sec +=1
        

