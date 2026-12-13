class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        for char in t:
            if char not in count or count[char] == 0:
                return False
            count[char] -= 1
        for item, value in count.items():
            if value != 0:
                return False
        return True

'''
s = "aac", t = "c"
hash_map = {a: 0, c: 0, e: 0, r: 0} 

'''

#TC: O(n)
#SC: O(n)
        
        
                
