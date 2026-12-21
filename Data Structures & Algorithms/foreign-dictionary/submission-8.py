class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        count = [0] * 26
        relation = defaultdict(list)
        n = len(words)

        for word in words:
            for c in word:
                relation[c]
        
        for i in range(0, n-1):
            str1 = words[i]
            str2 = words[i+1]

            min_len = min(len(str1), len(str2))

            if str1[:min_len] == str2[:min_len] and len(str1) > len(str2):
                return ""
            
            for j in range(min_len):
                if str1[j] != str2[j]:
                    count[ord(str2[j])-ord("a")] += 1
                    relation[str1[j]].append(str2[j])
                    break
        
        q = deque()
        res = ""
        
        for char in relation:
            if count[ord(char)-ord("a")] == 0:
                q.append(char)

        while q:
            top_char = q.popleft()
            res += top_char
            for nxt_char in relation[top_char]:
                count[ord(nxt_char)-ord("a")] -= 1
                if count[ord(nxt_char)-ord("a")] == 0:
                    q.append(nxt_char)
                    
        return res if len(res) == len(relation) else ""
                
        