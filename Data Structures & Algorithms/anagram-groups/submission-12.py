class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicty = defaultdict(list)
        n = len(strs)
        for string in strs:
            count = [0] * 128
            for j in range(len(string)):
                count[ord(string[j])] += 1
            dicty[tuple(count)].append(string)

        res = []

        for value in dicty.values():
            res.append(value)

        return res    
