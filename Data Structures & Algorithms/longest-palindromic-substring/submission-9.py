class Solution:
    def longestPalindrome(self, s: str) -> str:

        def expand(i):
            l = i - 1
            r = i + 1  
            c, f = i, i+1
            odd_count = 1
            ev_count = 0
            cur_longest = ''
            cur_longest_len = 0
            while l >= 0 and r < len(s) : 
                if s[l] == s[r]:
                    odd_count += 2
                    if odd_count > cur_longest_len:
                        cur_longest_len = odd_count
                        cur_longest = s[l:r+1]
                    l -=1
                    r +=1
                else:
                    break
            while c >= 0 and f < len(s):
                if s[c] == s[f]:
                    ev_count += 2
                    if ev_count > cur_longest_len:
                        cur_longest_len = ev_count
                        cur_longest = s[c:f+1]
                    f += 1
                    c -= 1
                else:
                    break
            return (cur_longest,cur_longest_len)


        cur_longest = s[0]
        cur_longest_len = 1

        for i in range(len(s)):
            new_longest,new_longest_len = expand(i)
            if new_longest_len > cur_longest_len:
                cur_longest_len = new_longest_len
                cur_longest = new_longest
        


        return cur_longest