class Solution(object):
    def mySqrt(self, x):
        if x<2:
            return x
        l, h = 1, x//2 # for BinarySearch
        while l<=h:
            mid=(l+h)//2
            sq = mid*mid
            if(sq==x):
                return mid
            elif(sq<x):
                l=mid+1
            elif(sq>x):
                h=mid-1
        return h