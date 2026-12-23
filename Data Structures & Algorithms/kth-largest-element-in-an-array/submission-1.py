import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Negating the values to make it a max-heap
        heap = [-x for x in nums]
        # then heapifying for a max-heap
        heapq.heapify(heap)
        out = None
        # Then popping k elements off 
        for i in range(k):
            out = -heapq.heappop(heap)
        
        return out
