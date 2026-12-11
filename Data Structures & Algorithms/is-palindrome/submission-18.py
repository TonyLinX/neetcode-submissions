class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        給你一個字串:
        是否為空字串?
        由那些字母組成?
        大小寫有區分嗎?
        有特定字母的處理嗎?
        """ 

        s = s.lower()
        n = len(s)
        left, right = 0, n-1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            
            if left > right:
                break
            elif s[left] != s[right]:
                return False
            elif s[left] == s[right]:
                left += 1
                right -= 1


        
        return True