class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        op=list()
        for i in range(len(nums)-1):
            for j in range(len(nums)):
                if nums[i]+nums[j]==target:
                    if i!=j:
                        op.append(i)
                        op.append(j)
                        return op
                    
        