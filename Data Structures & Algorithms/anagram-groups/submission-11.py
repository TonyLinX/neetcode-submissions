class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        dicty = defaultdict(list)

        n = len(strs)

        for string in strs:
            count = [0] * 128

            for c in string:
                count[ord(c)] += 1
            temp = tuple(count)

            dicty[temp].append(string)
        
        res = []

        for value in dicty.values():
            res.append(value)


        return res