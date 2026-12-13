from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        group = defaultdict(list)

        def getKey(wrd: str) -> str:

            freq = [0] * 26

            for c in wrd:
                freq[ord(c) - ord('a')] += 1
            
            return str(freq)
        
        for wrd in strs:
            k = getKey(wrd)
            group[k].append(wrd)
        
        return list(group.values())