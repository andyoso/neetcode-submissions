class Solution:
    def encode(self, strs: List[str]) -> str:
        output = []        
        for string in strs:
            length = len(string)
            output.append(str(length) + '#' + string)
        return "".join(output)
#TC: O(n), where n is the size of string
#SC: O(n) 
    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        digit = 0
        while i < len(s):
            if s[i] != '#':
                digit = digit * 10 + int(s[i])
                i += 1
            else:
                substring = s[i + 1: i + 1 + digit]
                output.append(substring)
                i = i + 1 + digit
                digit = 0
        return output
#TC: O(n), where n is the size of string
#SC: O(n)