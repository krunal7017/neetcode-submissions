class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Solution: DFS: traver throught the matrix, if there is a island "1" then do DFS and make island_count as 1 and
        while doing DFS convert all the island's 1 -> 0. Then repeat the same for all the elements in the grid..
        """
        num_of_island = 0

        def dfs(r, c):
            # Check if out of bounds or already water
            if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]) or grid[r][c] == '0':
                return
            
            # Mark as visited by sinking the land
            grid[r][c] = '0'
            
            # Visit neighbors
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1':
                    num_of_island += 1
                    dfs(i, j)
        
        return num_of_island
        


