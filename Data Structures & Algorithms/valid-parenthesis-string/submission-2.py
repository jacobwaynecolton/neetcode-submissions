from collections import deque
class Solution:

    def checkValidString(self, s: str) -> bool:

        # Keep track of opening parentheses positions and wildcards
        op_paren = deque([])
        wildcard = deque([])

        for i,ch in enumerate(s): 
            if ch == '*':
                wildcard.append(i)
            elif ch == '(':
                op_paren.append(i)
            else:
                if op_paren:
                    op_paren.pop()
                    continue
                elif wildcard:
                    wildcard.pop()
                else: 
                    return False

        while op_paren:
            cur_pos = op_paren.pop()

            if not wildcard:
                return False

            cur_wild_pos = wildcard.pop()
            if cur_pos < cur_wild_pos:
                continue
            else:
                return False

        return True

