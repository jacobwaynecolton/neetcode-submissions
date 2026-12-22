class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # Sliding window using two pointers. 
        # Have the window grow to the right and shrink from the left when invalid
        # Keep counts of the letters currently in the  window

        let_counts = {}

        l,r = 0,0
        max_window_size = 0
        cur_window_size = 0

        while r < len(s):
            
            if s[r] in let_counts:
                let_counts[s[r]] +=1
            else:
                let_counts[s[r]] = 1
            r += 1
            cur_window_size += 1

            max_val = max(let_counts.values(),default=0) 
            

            if (max_val + k) - cur_window_size < 0:
                let_counts[s[l]] -=1
                l +=1
                cur_window_size -= 1 

            if cur_window_size > max_window_size:
                max_window_size = cur_window_size
        
        return max_window_size
        
                 


            
            




        
            

            

            

        
        
            

