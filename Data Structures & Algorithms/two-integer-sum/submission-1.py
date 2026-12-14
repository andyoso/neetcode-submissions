class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        '''
        1. only have one pair of answer
        2. no duplicate value
        3. if no pair return -1
        '''
        seen = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in seen:
                return [seen[difference], i]
            seen[nums[i]] = i
        return -1

        #TC: O(n)
        #SC: O(n)