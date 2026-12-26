class Solution(object):
    def majorityElement(self, nums):
        num1 = num2 = None
        count1 = count2 = 0

        # First pass: Find candidates
        for num in nums:

            if num == num1:
                count1 += 1

            elif num == num2:
                count2 += 1

            elif count1 == 0:
                num1 = num
                count1 = 1

            elif count2 == 0:
                num2 = num
                count2 = 1

            else:
                count1 -= 1
                count2 -= 1

        # Second pass: Verify candidates
        ans = []
        n = len(nums)

        if nums.count(num1) > n // 3:
            ans.append(num1)

        if num2 != num1 and nums.count(num2) > n // 3:
            ans.append(num2)

        return ans