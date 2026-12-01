class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = {i: [] for i in range(numCourses)}

        for course, need in prerequisites:
            prereq[course].append(need)

        visited = set()

        def dfs(course):
            if course in visited:
                return False

            if prereq[course] == []:
                return True

            visited.add(course)

            for need in prereq[course]:
                if not dfs(need):
                    return False

            visited.remove(course)
            prereq[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True
