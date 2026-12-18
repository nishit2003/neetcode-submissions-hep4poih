class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        res = 0
        memo = {}
        def dfs(i,j):
            nonlocal res
            if i == len(text1) or j == len(text2):
                return 0
            if (i,j) in memo:
                return memo[(i,j)]
            
            if text1[i] == text2[j]:
                # Match: take the character
                res = 1 + dfs(i + 1, j + 1)
            else:
                # No match: try skipping either character
                skip1 = dfs(i + 1, j)
                skip2 = dfs(i, j + 1)
                res = max(skip1, skip2)

            memo[(i, j)] = res
            return memo[(i, j)]

        dfs(0,0)
        return res