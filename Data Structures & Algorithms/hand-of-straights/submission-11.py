from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count_hand = Counter(hand)
        hand = sorted(count_hand)          # 1. unique values only
        start = 0

        while True:
            # 2. permanently skip used-up cards
            while start < len(hand) and count_hand[hand[start]] == 0:
                start += 1
            if start == len(hand):         # 3. replaces total() == 0
                return True

            count = 0
            prev = None
            for i in range(start, len(hand)):
                num = hand[i]
                if count_hand[num] != 0 and (prev is None or prev == num - 1):
                    count += 1
                    count_hand[num] -= 1
                    prev = num

                if count == groupSize:
                    break
            else:
                return False
            

       



        

            


