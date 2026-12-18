class Solution:
    def partition(self, s: str) -> List[List[str]]:
        out = []
        cur = []

        def isPalindrome(start,end):
            for i in range((end-start)//2 + 1 ):
                if not s[start+i] == s[end-i]:
                    return False
            return True


        def dfs(cur_i):

            if cur_i == len(s):
                out.append(cur.copy())
            for j in range(cur_i,len(s)):
                if isPalindrome(cur_i,j):
                    cur.append(s[cur_i:j+1])
                    dfs(j+1)
                    cur.pop()
        dfs(0)
        return out
                
