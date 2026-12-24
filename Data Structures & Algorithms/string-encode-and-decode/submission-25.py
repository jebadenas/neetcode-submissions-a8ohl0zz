class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for word in strs:
            res += str(len(word)) + "#" + word

        return res 

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0

        # parse the int until delimiter and then get the substring after that delimiter
        while i < len(s):
            length = ""
            while s[i] != "#":
                length += s[i] 
                i += 1

            length = int(length)

            res.append(s[i+1:i+1+length])

            i += length + 1 
            length = ""
        return res 