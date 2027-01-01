
class Solution(object):
    def maxProduct(self, nums):
        currMax = nums[0]
        currMin = nums[0]
        maxi = nums[0]

        for i in range(1, len(nums)):

            tempMax = currMax * nums[i]
            tempMin = currMin * nums[i]

            currMax = max(nums[i], tempMax, tempMin)
            currMin = min(nums[i], tempMax, tempMin)

            maxi = max(maxi, currMax)

        return maxi
