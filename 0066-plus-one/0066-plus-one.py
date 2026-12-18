class Solution(object):
    def plusOne(self, digits):
        n=0
        l=len(digits)
        for i in range(l):
            n += digits[i] * (10**(l-i-1)) # Integer number
        n+=1 # Incremented
        list=[] # number list(reversed)
        res=0
        while(n>0):
            r=n%10
            list.append(r)
            n=n//10
        return list[::-1]