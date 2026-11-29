class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        visited = {}
        for num in nums:
            visited[num] = visited.get(num, 0) + 1

        for element in visited.keys():
            if visited[element] > 1:
                return element
        
        