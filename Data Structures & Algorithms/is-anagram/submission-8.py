class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """
        有沒有空字串
        什麼字母組成
        有沒有區大小寫
        其他非數字字母如何處裡
        """

        counts = [0]* 26
        n, m = len(s), len(t)

        if n != m:
            return False
            
        for i in range(0, len(s)):
            counts[ord(s[i]) - ord("a")] += 1
            counts[ord(t[i]) - ord("a")] -= 1
        
        for count in counts:
            if count != 0:
                return False
            

        return True