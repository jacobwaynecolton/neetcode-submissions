from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        count_hand = Counter(hand)

        hand = sorted(count_hand)

        while True:
            count = 0
            prev = None
            for num in hand:
                if count_hand[num] != 0 and (prev == None or prev == num-1):
                    count +=1 
                    count_hand[num] -= 1
                    prev = num
            
                if count == groupSize:
                    if count_hand.total() == 0:
                        return True
                    break
                
            else:
                return False 

            

       



        

            


