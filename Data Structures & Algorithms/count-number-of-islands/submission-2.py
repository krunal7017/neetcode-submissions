"""
Do DFS on the problem, first iterate over the whole 2d grid and then if find a 1 then do dfs and have count incremented!

"""

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows, cols = len(grid), len(grid[0])
        # print("rows is", rows, " and  cols is", cols)
        # visit = set()

        def dfs(i, j):
            # print("i is", i, " and  j is", j)
            if i<0 or i>rows-1 or j<0 or j>cols-1 or grid[i][j] == "0":
                return

            grid[i][j] = '0'
            dfs(i-1, j)
            dfs(i+1, j)
            dfs(i, j-1)
            dfs(i, j+1)
            return

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)
        
        return count

        