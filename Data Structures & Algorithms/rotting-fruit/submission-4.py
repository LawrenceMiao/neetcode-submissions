from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque([])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i, j))

        if len(queue) == 0:
            for i in range(len(grid)):
                for j in range(len(grid[0])):
                    if grid[i][j] == 1:
                        return -1
            return 0

        depth = 0
        while queue:
            queue_size = len(queue)

            for i in range(queue_size):
                curr_loc = queue.popleft()

                directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

                for direction in directions:
                    if curr_loc[0] + direction[0] >= 0 and curr_loc[0] + direction[0] < len(grid) and curr_loc[1] + direction[1] >= 0 and curr_loc[1] + direction[1] < len(grid[0]):
                        if grid[curr_loc[0] + direction[0]][curr_loc[1] + direction[1]] == 1:
                            queue.append((curr_loc[0] +direction[0], curr_loc[1] + direction[1]))
                            grid[curr_loc[0] + direction[0]][curr_loc[1] + direction[1]] = 2
            depth += 1

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1

        return depth - 1
                
