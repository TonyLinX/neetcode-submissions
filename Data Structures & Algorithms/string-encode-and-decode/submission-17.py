class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        n = len(strs)
        for i in range(n):
            string = strs[i]
            k = len(string)
            res.append(str(k))
            res.append("#")
            res.append(string)
        
        return "".join(res)

        
    def decode(self, s: str) -> List[str]:
        n = len(s)

        res = []

        left = right = 0

        while right < n:
            while s[right] != "#":
                right += 1
            k = int(s[left:right])
            string = s[right+1 : right + 1 + k]
            res.append(string)
            left = right = right + 1 + k

        return res
        