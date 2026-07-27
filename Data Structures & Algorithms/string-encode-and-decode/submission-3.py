class Solution:

    def encode(self, strs: List[str]) -> str:
        ret = ""
        for string in strs:
            ret += f"{len(string)}#{string}"
        print(ret)
        return ret

    def decode(self, s: str) -> List[str]:
        cursor = 0
        ret = []
        while (cursor < len(s)):
            block = s.find("#", cursor)
            lenOfBlock = int(s[cursor:block])
            ret.append(s[block + 1: block + 1 + lenOfBlock])
            cursor = lenOfBlock + 1 + block
        return ret