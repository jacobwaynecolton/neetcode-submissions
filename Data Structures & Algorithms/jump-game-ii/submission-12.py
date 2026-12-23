class Solution:
    def jump(self, nums: List[int]) -> int:
        # For all the jump options of the current position, which (in combination with the jump from where it lands)
        # will go the furthest



        cur_num = nums[0]
        cur_num_i = 0
        jump_count = 0

        if len(nums) == 1:
            return 0

        while True:

            jump_count += 1
            highest_dist_i = 0
            highest_dist = 0
    
            for i in range(cur_num,-1,-1):
                new_num_i = i + cur_num_i
                if new_num_i >= len(nums) - 1:
                    return jump_count
                
                new_num = nums[new_num_i]

                if new_num_i + new_num >= len(nums) - 1:
                    return jump_count + 1
                
                elif new_num_i + new_num > highest_dist:
                    highest_dist_i = new_num_i
                    highest_dist = new_num_i + new_num
                print(f"{new_num_i+cur_num_i} {jump_count} highest = {highest_dist}")
            cur_num_i  = highest_dist_i
            cur_num = nums[highest_dist_i]
            
        
        return jump_count



                

