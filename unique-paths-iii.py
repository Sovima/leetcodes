from itertools import permutations
from itertools import product
class Solution:
    def uniquePathsIII(self, grid: list[list[int]]) -> int:
        # Lets go the DFS route 

        start = [(i, j) for i, j in product(range(len(grid)), range(len(grid[0]))) if grid[i][j] == 1][0]
        end = [(i, j) for i, j in product(range(len(grid)), range(len(grid[0]))) if grid[i][j] == 2][0]
        desired_len = sum([1 for i, j in product(range(len(grid)), range(len(grid[0]))) if grid[i][j] == 0]) + 1

        def count_paths(node, path_len):
            a = node[0]
            b = node[1]
            if a < 0 or a >= len(grid) or b < 0 or b >= len(grid[0]): return 0
            grid_val = grid[a][b]
            if grid_val == 3 or grid_val == 4 or grid_val == -1:
                return 0
            if grid_val == 2 and path_len == desired_len: return 1
            elif grid_val == 2: return 0
            # mark visited for now
            grid[a][b] += 3
            up = [a - 1, b]
            down = [a + 1, b]
            left = [a, b - 1]
            right = [a, b + 1]
            path_count = count_paths(up, path_len + 1) + count_paths(down, path_len + 1) + count_paths(left, path_len + 1) + count_paths(right, path_len + 1)

            # mark back as unvisited
            grid[a][b] -= 3
            return path_count
        return count_paths(start, 0)
             
            
                

        
