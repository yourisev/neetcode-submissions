class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for wrd in strs:
            sz_wrd = len(wrd)
            res = res + "#" + str(sz_wrd) + "#" + wrd + "#"
        return res

    ## #5#Hello##5#World#
    def decode(self, s: str) -> List[str]:

        res = []
        i = 0

        while i < len(s):
            wrd_sz = 0
            while i < len(s) and s[i] == '#':
                i += 1
            tmp_sz = s[i] if i < len(s) else "0"
            i += 1
            while i < len(s) and s[i] != '#':
                tmp_sz = tmp_sz + str(s[i])
                i += 1
            start = i + 1
            wrd_sz = int(tmp_sz)
            if start + wrd_sz <= len(s):
                res.append(s[start: start+wrd_sz])
                i += wrd_sz + 1
        
        return res

