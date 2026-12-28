class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
       # So this looks like it can be solved as a graphing problem
       # where no cycle can be detected

        dependencies = {}

        for prereq in prerequisites:
            dependencies.setdefault(prereq[1],set()).add(prereq[0])
        
        # Traversing the created graph and looking for a cycle 
        # keeping track of which courses are already safe (no cycles)
        safe = set()

        def check_dependencies(course,seen):
            if course not in dependencies or not dependencies[course]:
                return True
            seen.add(course)

            for sub_course in dependencies[course]:
                if sub_course in seen:
                    return False
                if sub_course in safe:
                    continue 
                else:

                    if not check_dependencies(sub_course,seen):
                        return False

            seen.remove(course)
            safe.add(course)
            return True 

        # print(dependencies)
        for course in dependencies:
            cur_val = check_dependencies(course,set())
            # print(f"{cur_val} for {course}")
            if cur_val:
                safe.add(course)
            else:
                return False
        
        return True







        