class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        res = 0 

        l = 0
        r = len(heights) - 1

        while l < r:

            height = min(heights[l], heights[r])

            vol = height * (r - l)
            res = max(res, vol)

            if heights[l] >= heights[r]:
                r -= 1
            else:
                l += 1

        
        return res