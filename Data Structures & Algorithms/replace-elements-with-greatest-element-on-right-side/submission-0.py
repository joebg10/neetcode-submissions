class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        lenOfArray = len(arr)
        for i in range(1, lenOfArray):
            maxOfRest = max(arr[i:lenOfArray])
            arr[i - 1] = maxOfRest
        arr[-1] = -1
        return arr