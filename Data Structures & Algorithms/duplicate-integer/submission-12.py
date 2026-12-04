class Solution:
    def hasDuplicate(self, nums: li[int]) -> bool:
        li=[]
        for i in range(len(nums)):
            if nums[i] not in li:
               li.append(nums[i])
               if i==len(nums)-1:
                return False
            else:
                return True        
        return False
         