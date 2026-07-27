class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        collection = defaultdict(int)
        for num in nums:
            collection[num] += 1
        
        counts = sorted(collection.items(), key=lambda item: item[1], reverse=True)
        return [k for k,v in counts[:k]]