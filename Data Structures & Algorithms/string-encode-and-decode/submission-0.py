class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for s in strs:
            part = str(len(s)) + "#" + s
            parts.append(part)
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        strs = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            strs.append(s[j+1:j+1+length])
            i = length + 1 + j
        return strs
