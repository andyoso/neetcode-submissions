class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set = set(nums)
        longest = 0
        for num in hash_set:
            if (num - 1) not in hash_set:
                longer = 1
                while (num + 1) in hash_set:
                    longer += 1
                    num += 1
                longest = max(longest, longer)
        return longest
#TC: O(n)
#SC: O(n)
       