class Solution:
    def find(self, word1, word2, i, j, memo):
        if i<=0 :
            return  j
        
        if j<=0:
            return i  
        
        if memo[i][j] != -1:
            return memo[i][j]  

        if word1[i-1] == word2[j-1]:
            memo[i][j] = 0+self.find(word1,word2,i-1,j-1,memo)
        else:
            memo[i][j] = 1+min(self.find(word1,word2,i,j-1,memo),self.find(word1,word2,i-1,j,memo),self.find(word1,word2,i-1,j-1,memo))    
        return memo[i][j]    


    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)
        memo = [[-1 for _ in range(n+1)] for _ in range(m+1)]
        return self.find(word1,word2,m,n,memo)
