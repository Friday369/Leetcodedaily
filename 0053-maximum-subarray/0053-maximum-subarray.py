class Solution(object):
    def maxSubArray(self, nums):
        current = nums[0]
        maximum = nums[0]

        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])

            maximum = max(maximum, current)
            if current<0:
                current=0


        return maximum