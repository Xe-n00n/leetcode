class Solution:
    def maximumPossibleSize(self, nums: List[int]) -> int:
        stack = []
        for num in nums:
            while stack and stack[-1] > num: 
                break
            else:
                stack.append(num)
        print(stack)
        return len(stack)