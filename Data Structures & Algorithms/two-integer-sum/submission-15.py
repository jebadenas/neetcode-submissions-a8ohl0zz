class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numToIndex = {}

        for i in range(len(nums)):
            curr = nums[i]

            difference = target - curr

            if difference in numToIndex:
                return [numToIndex[difference], i]
            
            numToIndex[nums[i]] = i

        return 