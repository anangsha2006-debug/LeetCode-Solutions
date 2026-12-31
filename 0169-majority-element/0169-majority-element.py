class Solution(object):
    def majorityElement(self, nums):
        loc = {}
        for i in nums:
            if i in loc:
                loc[i] += 1
            else:
                loc[i] = 1
        maxi = max(loc.values())
        for k in loc:
            if loc[k] == maxi:
                return k