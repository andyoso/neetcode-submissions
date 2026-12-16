import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        
        '''
        count = {}
        heap = []
        result = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
        for num, frequency in count.items():
            heapq.heappush(heap, (frequency, num))
            if len(heap) > k:
                heapq.heappop(heap)
        for fre, num in heap:
            result.append(num)
        return result
            