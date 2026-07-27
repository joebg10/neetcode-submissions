class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        curr = 0
        maxc = 0
        for x in nums:
            if x == 1:
                curr += 1
                maxc = max(maxc, curr)
            if x == 0:
                curr = 0
        return maxc