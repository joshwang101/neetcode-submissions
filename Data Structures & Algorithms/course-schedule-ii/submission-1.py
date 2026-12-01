class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereq = {i: [] for i in range(numCourses)}
        for course, need in prerequisites:
            prereq[course].append(need)

        visited  = set()  # fully processed nodes (safe)
        path_set  = set()  # nodes in the current path (cycle detection)
        path = []

        def dfs(course):
            if course in path_set:   # cycle detected
                return False
            if course in visited:   # already fully processed, skip
                return True

            path_set.add(course)
            
            # check course prereqs
            for need in prereq[course]:
                if not dfs(need):
                    return False

            path_set.remove(course)
            visited.add(course)
            path.append(course)    # append AFTER all prereqs are done
            return True

        for course in range(numCourses):
            if not dfs(course):
                return []

        return path