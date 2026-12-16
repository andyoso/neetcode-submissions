import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        [[], []....]
        '''
        count = {}
        buckets = []
        result = []
        for num in nums:
            count[num] = count.get(num, 0) + 1
        for _ in range(len(nums) + 1):
            buckets.append([])
        for num, frequency in count.items():
            buckets[frequency].append(num)
        for i in range(len(buckets) - 1, -1 , -1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k: 
                    return result
            