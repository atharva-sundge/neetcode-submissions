class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for w in strs:
            parts.append(str(len(w)))
            parts.append('#')
            parts.append(w)
        return "".join(parts)


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        n = len(s)
        while i < n:
            j = i
            while j < n and s[j] != '#':
                j += 1
            L = int(s[i:j])
            j += 1
            res.append(s[j:j+L])

            i=j+L
        return res
