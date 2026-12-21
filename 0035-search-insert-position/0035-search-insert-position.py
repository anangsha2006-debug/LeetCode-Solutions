class Solution(object):
    def searchInsert(self, nums, target):
        l,h = 0,len(nums)
        if target>nums[-1]:
            return h
        while h>0:
            while l<=h:
                mid = (l+h)/2
                if(target == nums[mid]):
                    return mid
                elif(target < nums[mid]):
                    h=mid-1
                elif(target > nums[mid]):
                    l=mid+1       # search for target in nums
            if target not in nums:
                nums.append(target)
                nums.sort()
                return nums.index(target)
        return h