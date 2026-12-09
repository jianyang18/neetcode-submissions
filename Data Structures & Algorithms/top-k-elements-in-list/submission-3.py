class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)               #Counter: O(n)
        heap = []

        for n, c in count.items():
            heapq.heappush(heap, (c, n))    #push: O(logn)
            if len(heap) > k:
                heapq.heappop(heap)         #pop: O(logn)
        
        return [n for _, n in heap]
