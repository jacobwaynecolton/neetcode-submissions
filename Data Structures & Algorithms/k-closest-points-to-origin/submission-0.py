import heapq,math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

       # It seems as though we could simply create a min heap then return the first k from it 

        min_heap = []

        for idx, point in enumerate(points):
            dist = math.sqrt((0 - point[0])**2 + (0 - point[1])**2)
            heapq.heappush(min_heap, (dist,idx))
        out = []
        for i in range(k):
            out.append(points[heapq.heappop(min_heap)[1]])
        return out
    