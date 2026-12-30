class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        nums.sort()

        # iterate through each element
        # if it is already above 0 then there are no solutions
        # at each element we run two pointers 
        # we check if the the three elements we have add to zero
        # if sum is more than zero we decrease by moving the right pointer back
        # if sum less than zero we inxrease by moving the left pointer up

        for i, cur in enumerate(nums):
            
            if cur > 0:
                break

            if i > 0 and cur == nums[i-1]:
                continue

            l = i + 1
            r = len(nums) - 1

            while l < r:
                curSum = cur + nums[l] + nums[r]

                if curSum == 0:
                    res.append([cur, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
                elif curSum < 0:
                    l += 1
                else:
                    r -= 1


        return res
        