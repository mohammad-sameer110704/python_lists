class Solution:
    def majorityElement(self, nums):
        count = {}
        for num in nums:
            if num in count :
                count[num] = count[num] + 1
            else :
                count[num] = 1
        for value in count.value():
            if value > len(nums)/2:
                return value