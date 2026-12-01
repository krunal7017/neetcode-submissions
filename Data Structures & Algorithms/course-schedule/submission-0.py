class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        
        visitSet = set()

        def dfs(crs):
            print("crs is", crs)
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True
            visitSet.add(crs)
            for pre in preMap[crs]:
                isPossible = dfs(pre)
                if not isPossible:
                    return False
            preMap[crs] = []
            visitSet.remove(crs)
            return True

        for crs in range(numCourses):
            isPossible = dfs(crs)
            if not isPossible:
                return False
        return True    