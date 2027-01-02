class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        
        charSet = set()

        l = 0
        r = 1

        res = 1
        charSet.add(s[l])

        while l <= r and r < len(s):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            
            charSet.add(s[r])
            curLength = r - l + 1
            res = max(res, curLength)

            r += 1

        return res
            
