class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        list.sort(nums)
        s=sorted(set(nums))
        if list(s)==nums:
            return False
        else:
            return True
        
    