class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = [0] * 128
        n = len(s)
        if len(s) != len(t):
            return False

            
        for i in range(n):
            count[ord(s[i])] += 1
            count[ord(t[i])] -= 1
        
        for value in count:
            if value != 0:
                return False

        
        return True