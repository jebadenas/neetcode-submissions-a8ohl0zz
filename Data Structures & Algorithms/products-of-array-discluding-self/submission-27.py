class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 1, 1, 1]
        # [1, 1, 2, 8]
        # [48, 24, 12, 8]

        res = [1] * len(nums)

        i = 1

        while i < len(nums):
            res[i] = res[i] * nums[i-1] * res[i-1]
            i += 1

        postfix = 1

        for i in range(len(nums) - 1, -1, -1):
            res[i] = res[i] * postfix
            postfix = postfix * nums[i]

        return res   