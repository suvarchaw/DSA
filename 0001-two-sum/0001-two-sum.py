class Solution(object):
    def twoSum(self, nums, target):
       for i in range (len(nums)):
        search=target-nums[i]
        for j in range(i+1,len(nums)):
            if search==nums[j]:
                return [i, j] 


        