class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = {}
        for parent, child in prerequisites:
            adjList.setdefault(parent, []).append(child)
            adjList.setdefault(child, [])

        def no_cycle(node, visited):
            if node in memo:
                return memo[node]

            if node in visited:
                return False
            
            visited.add(node)
            for neighbor in adjList[node]:
                if no_cycle(neighbor, visited):
                    continue
                else:
                    return False
            memo[node] = True
            visited.remove(node)
            return memo[node]

        memo = {}
        match prerequisites:
            case [[]]:
                return True
            case []:
                return True
            case _:
                for node in adjList:
                    if no_cycle(node, set()):
                        continue
                    else:
                        return False
        return True
    