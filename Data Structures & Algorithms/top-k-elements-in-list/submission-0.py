class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        pair = []
        output = []
        for num in nums:
            count[num] = count.get(num , 0) + 1
        for key, value in count.items():
            pair.append((value, key))
        pair.sort(reverse = True)
        for value, key in pair:
            if len(output) < k:
                output.append(key)
        return output

        #TC: O(nlogn)
        #SC: O(n)