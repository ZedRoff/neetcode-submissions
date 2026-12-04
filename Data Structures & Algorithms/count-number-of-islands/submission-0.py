class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        k1 = 0
        n = 0
        while k1 < len(grid):
            k2 = 0
            while k2 < len(grid[k1]):
                if grid[k1][k2] == '1':
                    stack = [[k1,k2]]
                    while len(stack) != 0:
                        elt = stack.pop()
                        k3 = elt[0]
                        k4 = elt[1]
                        grid[k3][k4] = '0'
                        if k3+1 < len(grid):
                            if grid[k3+1][k4] == '1':
                                stack.append([k3+1,k4])
                        if k3-1 >= 0:
                            if grid[k3-1][k4] == '1':
                                stack.append([k3-1,k4])
                        if k4+1 < len(grid[k3]):
                            if grid[k3][k4+1] == '1':
                                stack.append([k3,k4+1])
                        if k4-1 >= 0:
                            if grid[k3][k4-1] == '1':
                                stack.append([k3,k4-1])
                    n+=1
                k2 += 1
            k1 += 1
        return n
                    