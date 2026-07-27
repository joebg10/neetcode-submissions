class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        collection = defaultdict(list)
        for string in strs:
            collection["".join(sorted(string))].append(string)
        
        return list(collection.values())