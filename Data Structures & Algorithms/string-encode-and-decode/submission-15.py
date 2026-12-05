class Solution:
    """
    * 題目: 給你一個 list，裡面都是 string 丟給 encoder 要組成一個string，
    再丟給 decoder 把它變回原本的樣子。
    * 想法: 記錄每一個 string 的長度，然後加在string前面，但是你並不知道這個
    string本身多長，所以需要一個符號來截斷，string本身長度，跟string本身，這
    裡就用@，所以變成 length@string1.....。 decoder 就是知道長度，切開所有
    string 加到另一個 list。 T:O(N), S:O(N)。
    """
    def encode(self, strs: List[str]) -> str:

        res = ""
        for string in strs:
            length = len(string)
            res += str(length)+"@"+string
        return res
            
    def decode(self, s: str) -> List[str]:
        n = len(s)
        res = []
        i=0
        while i < n:
            j = i
            while s[j] != "@":
                j += 1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+1+length

        return res
