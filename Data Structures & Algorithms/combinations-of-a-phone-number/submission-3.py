class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        representations = {
            2: ['a','b','c'],
            3: ['d','e','f'],
            4: ['g','h','i'],
            5: ['j','k','l'],
            6: ['m','n','o'],
            7: ['p','q','r','s'],
            8: ['t','u','v'],
            9: ['w','x','y','z'],
        }

        out = []

        def dfs(dig_i,cur_str):
            if dig_i == len(digits):
                return

            for letter in representations[int(digits[dig_i])]:
                if dig_i == len(digits) - 1:
                    out.append(cur_str+letter)
                else:
                    dfs(dig_i+1,cur_str+letter)

        
        dfs(0,'')
        return out