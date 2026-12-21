class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        seen = {}

        def dfs(i,j):
            if i == m-1 and j == n-1:
                return 1
            if (i,j) in seen:
                return seen[(i,j)]

            if i+1 <= m:
                down = dfs(i+1,j)
            else:
                down = 0
            if j+1 <= n:
                right = dfs(i,j+1)
            else:
                right = 0
            total = down + right
            seen[(i,j)] = total
            return total



        return dfs(0,0)
        