class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sortedS, sortedT = "".join(sorted(s)) , "".join(sorted(t))
        print(sortedS, sortedT)
        return sortedS == sortedT
