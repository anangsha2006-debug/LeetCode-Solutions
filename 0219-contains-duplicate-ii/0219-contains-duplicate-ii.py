class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        seen = {}
        for i, v in enumerate(nums):
            if v in seen and abs(i - seen[v]) <= k:
                return True
            else:
                seen[v] = i
        return False