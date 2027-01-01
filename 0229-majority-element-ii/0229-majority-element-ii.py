
class Solution(object):
    def majorityElement(self, nums):
        count1 = 0
        count2 = 0
        num1 = None
        num2 = None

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

        output = []

        if nums.count(num1) > len(nums)//3:
            output.append(num1)

        if nums.count(num2) > len(nums)//3 and num1 != num2:
            output.append(num2)

        return output
