class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        """
        * 題目: 給你一個先前條件，以及所需要修的課程。按照他的先前條件修課，修完結果
        如果等於所需要修的課程數量，回傳 true。
        * 想法: 使用 dict 去建立目前修課過程先前條件的關係。 
        key 代表某課， value 用一個 list
        記錄每堂課在修之前需要先修哪些課程，那可以多用一個 count list 去記錄每堂課
        目前還剩下幾堂先修課，當 == 0 代表可以先修這堂課，修完這堂課，修完課數量+=1
        也要更新 dict 的目前修課關係以及 count list ，只要某個課程先修課變成 0，
        就可以修這堂課。 直到目前都沒有課可以修，最後比較修課玩得結果數量與所需修德
        課程數量是否一致。
        T:O(V+E) , S:O(V+E)
        """
        res = 0

        graph = defaultdict(set)
        count = [0] * numCourses
        for a, b in prerequisites:
            graph[b].add(a)
            count[a] += 1

        q = deque()

        for i in range( len(count)):
            if count[i] == 0:
                q.append(i)
        
        while q:
            course = q.popleft()
            # print(course)
            res += 1
            temp = graph[course]
            for cour in temp:
                count[cour] -= 1
                if count[cour] == 0:
                    q.append(cour)

        # print(res)
        return res == numCourses



        