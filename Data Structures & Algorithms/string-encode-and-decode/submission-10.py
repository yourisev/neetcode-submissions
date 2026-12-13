class Solution:

    def encode(self, strs: List[str]) -> str:

        encoded = ""

        for wrd in strs:
            sz_wrd = len(wrd)
            encoded = encoded + "#" + str(sz_wrd) + "#" + wrd + "#"
        
        return encoded

    def decode(self, s: str) -> List[str]:

        res = []
        i = 0

        while i < len(s):

            while i < len(s) and s[i] == '#':
                i += 1
            
            wrd_sz = s[i] if i < len(s) else "0"
            i += 1
            while i < len(s) and s[i] != '#':
                wrd_sz = wrd_sz + s[i]
                i += 1
            
            wrd_sz = int(wrd_sz)
            start = i + 1

            if start + wrd_sz < len(s):
                res.append(s[start:start + wrd_sz])
                i = i + wrd_sz + 1
            
        return res