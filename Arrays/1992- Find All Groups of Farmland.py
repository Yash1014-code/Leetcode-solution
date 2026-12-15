class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        ans = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    r1 = i
                    c1 = j
                    while r1+1 < m and land[r1+1][j]==1:
                        r1+=1  
                    while c1+1 < n and land[i][c1+1]:
                        c1+=1
                    ans.append([i,j,r1,c1])
                    for r in range(i,r1+1):
                        for c in range(j,c1+1):
                            land[r][c]=0
        return ans                             

        
