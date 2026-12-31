class Solution(object):
    def singleNumber(self, nums):
        index = 0
        for i in nums:
            index = index ^ i
        return index
        