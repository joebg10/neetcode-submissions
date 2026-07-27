class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numCount = {}
        for x in nums:
            if x in numCount:
                return True
            numCount[x] = 1
        return False