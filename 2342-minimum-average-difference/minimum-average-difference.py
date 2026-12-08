class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_avg = float('inf')
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)
        prefix[0] = nums[0]
        suffix[-1] = nums[-1]
        for i in range(1, len(nums)):
            prefix[i] = prefix[i - 1] + nums[i]
        for i in range(len(nums)- 2, -1 , -1 ):
            suffix[i] = suffix[i + 1] + nums[i]
        index = -1
        for i in range(len(nums) -1):
            current_avg = abs(prefix[i]//(i+1) - (suffix[i] - nums[i])//(len(nums)- i -1))
            if current_avg < min_avg:
                min_avg = min(min_avg, current_avg)
                index = i

        i = len(nums) - 1
        current_avg = abs(prefix[i]//(i+1) - (suffix[i] - nums[i])//(len(nums)- i))
        if current_avg < min_avg:
            min_avg = min(min_avg, current_avg)
            index = i
        return index
            