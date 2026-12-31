class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)

        curLeftMax = 0
        for i in range(len(maxLeft)):
            maxLeft[i] = curLeftMax
            curLeftMax = max(height[i], curLeftMax)

        curRightMax = 0
        for i in range(len(maxRight) - 1, -1, -1):
            maxRight[i] = curRightMax
            curRightMax = max(height[i], curRightMax)

        res = 0

        for i, val in enumerate(height):
            res += max(0, min(maxLeft[i], maxRight[i]) - val) 

        return res

    