class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sortedS, sortedT = "".join(sorted(s)) , "".join(sorted(t))
        return sortedS == sortedT
