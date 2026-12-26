import heapq
from collections import deque
from collections import Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        # Greedy algorithms in this variation are going for the biggest pile of tasks first


        # First creating a dictionary with counts of each task type
        tsk_count = Counter(tasks)

        # Creating  a heap from the hashmap's values
        tsk_count_heap = [-x for x in tsk_count.values()]
        heapq.heapify(tsk_count_heap)

        waiting = deque()


        cycles = 0

        while waiting or tsk_count_heap:
            if waiting and waiting[-1][0] <= cycles:
                heapq.heappush(tsk_count_heap,-waiting.pop()[1])
            cycles += 1
            if tsk_count_heap:
                val = -heapq.heappop(tsk_count_heap)
                val -= 1

                if val != 0:
                    waiting.appendleft((n+cycles,val))



        return cycles



       

