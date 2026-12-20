class Solution:
    def solve(self, board: List[List[str]]) -> None:
       # Iterate around the edges of the board, finding the start of O nodes
       # and expanding internally keeping them as O nodes

        seen = set()
        rim_O = set()
        inside_O = set()

    
        # Iterating over the top and bottom rows 
        for i in range(len(board[0])):
            # If the square before it is already counted, dont count it as an
            # O group, because they are attached
            if board[0][i] == 'O':
                if i > 0 and board[0][i-1] == 'O':
                    continue
                else:
                    rim_O.add((0,i))
            
            if board[len(board)-1][i] == 'O':
                if i > 0 and board[len(board)-1][i-1] == 'O':
                    continue
                else:
                    rim_O.add((len(board)-1,i))

        # Iterating over the columns, excluding top and bottom entries:
        for j in range(1,len(board)-1):
            if board[j][0] == 'O':
                if j > 0 and board[j-1][0] == 'O':
                    continue
                else:
                    rim_O.add((j,0))
            
            if board[j][len(board[0])-1] == 'O':
                if j > 0 and board[j-1][len(board[0])-1] == 'O':
                    continue
                else:
                    rim_O.add((j,len(board[0])-1))               

            

        
        # For every rim_O expand inward
        def dfs(i,j):
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return
            if (i,j) in seen:
                return
            if board[i][j] == 'X':
                seen.add((i,j))
                return
            
            if board[i][j] == 'O':
                inside_O.add((i,j))

            
            seen.add((i,j))
            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)

        for node in rim_O:
            dfs(node[0],node[1])

        print(rim_O)
        print(inside_O)
        
        # Iterating through the grid and turning all the O's not marked into X's
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O' and (i,j) not in rim_O and (i,j) not in inside_O:
                    board[i][j] = 'X'

        


            



