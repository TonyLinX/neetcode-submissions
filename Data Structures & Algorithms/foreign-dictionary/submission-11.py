class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        n = len(words)
        dicty = defaultdict(list)
        count = [0] * 26

        for word in words:
            for c in word:
                dicty[c]

        for i in range(0, n-1):
            str1 = words[i]
            str2 = words[i+1]

            minlen = min(len(str1), len(str2))

            if str1[:minlen] == str2[:minlen] and len(str2) < len(str1):
                return ""
            
            
            for j in range(0, minlen):
                if str1[j] != str2[j]:
                    count[ord(str2[j]) - ord("a")] += 1
                    dicty[str1[j]].append(str2[j])
                    break
        
        q = deque()
        
        for char in dicty:
            if count[ord(char) - ord("a")] == 0:
                q.append(char)

        temp = []
        while q:
            top = q.popleft()
            temp.append(top)
            for nxt_char in dicty[top]:
                count[ord(nxt_char) - ord("a")] -= 1
                if count[ord(nxt_char) - ord("a")] == 0:
                    q.append(nxt_char)

        res = "".join(temp)
        print(res, temp)
        return res if len(res) == len(dicty) else ""
                    