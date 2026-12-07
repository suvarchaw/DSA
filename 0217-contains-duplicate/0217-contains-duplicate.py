class Solution(object):
    def containsDuplicate(self, nums):
        results={}
        for i in nums:
            if i in results:
                results[i]+=1
            else:
                results[i]=1
            if results[i]>1:
                return True
        return False
    
