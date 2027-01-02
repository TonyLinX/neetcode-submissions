class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        res = 0
        dicty = defaultdict(list)
        count = [0] * numCourses

        for i in range(numCourses):
            dicty[i]
        
        for pre in prerequisites:
            dicty[pre[1]].append(pre[0])
            count[pre[0]] += 1
        
        q = deque()
        for i in range(len(count)):
            if count[i] == 0:
                q.append(i)
        
        while q:
            top = q.popleft()
            print("top", top)
            res += 1
            for course in dicty[top]:
                count[course] -= 1
                if count[course] == 0:
                    q.append(course)
        print(res)
        return res == numCourses