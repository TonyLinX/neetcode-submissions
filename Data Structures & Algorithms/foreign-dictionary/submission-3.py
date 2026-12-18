class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        dicty = defaultdict(list)
        count = [0] * 128

        for word in words:
            for c in word:
                dicty[c]
    
        res = ""
        for i in range(0, n-1):
            str1 = words[i]
            str2 = words[i+1]

            minlen = min(len(str1), len(str2))
            if str1[:minlen] == str2[:minlen] and len(str2) < len(str1):
                return ""

            for i in range(minlen):
                if str1[i] != str2[i]:
                    dicty[str1[i]].append(str2[i])
                    count[ord(str2[i])] += 1
                    break
            
        q = deque()
        
        for char in dicty:
            if count[ord(char)] == 0:
                q.append(char)
        
        while q:
            top = q.popleft()
            res += top
            
            for char in dicty[top]:
                count[ord(char)] -= 1
                if count[ord(char)]  == 0:
                    q.append(char)
        

        return res if len(res) == len(dicty) else "" 
            
                
        

            
        