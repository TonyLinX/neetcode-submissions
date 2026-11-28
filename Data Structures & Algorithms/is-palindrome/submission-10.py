class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        * 核心: 判斷是否是回文
        * 想法:
            * 有解: 題目有說，忽略大小寫，以及所有非字母的字母。從左邊以及右邊忽略所有非字母，找到字母後，轉乘小寫，比對是否相同，相同就繼續找下一個
            字母直到 left > right。 只要不同就馬上回傳 fasle
        """
        n = len(s)
        left, right = 0, n-1

        while left <= right:
            while (left <= right) and not s[left].isalnum() :
                left += 1

            if left > right:
                break

            temp = s[left].lower()

            while (left <= right) and not s[right].isalnum():
                right -= 1

            if left > right:
                break

            temp1 = s[right].lower()

            if temp != temp1:
                return False
                
            left += 1
            right -= 1
         



        return True
