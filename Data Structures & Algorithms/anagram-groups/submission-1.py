class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}
        for string in strs:
            count = [0] * 26
            for char in string:
                index = ord(char) - ord('a')
                count[index] += 1
            count = tuple(count)
            if count not in hash_map:
                hash_map[count] = []
            hash_map[count].append(string)
        return list(hash_map.values())

#TC: O(n * m)
#SC: O(n)
            