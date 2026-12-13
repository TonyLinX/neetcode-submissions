class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        n = len(strs)

        for i in range(n):
            string = strs[i]
            l = len(string)
            temp = str(l)+"@"+string
            res.append(temp)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        left, right = 0, 0
        n = len(s)
        while left < n:
            while s[right] != "@":
                right += 1
            l = int(s[left:right])
            string = s[right+1:right+1+l]
            res.append(string)
            left = right+1+l
            right = left
        
        return res
