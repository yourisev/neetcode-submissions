class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for n in nums:
            old = freq.get(n,0)
            freq[n] = old + 1
        
        tmp = []

        for ke, val in freq.items():
            tmp.append((val,ke))
        
        tmp = sorted(tmp)
        return [tmp[-i][1] for i in range(1,k+1)]
